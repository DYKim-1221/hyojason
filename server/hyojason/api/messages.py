from fastapi import APIRouter, UploadFile

from ..deps import ReaderDep
from ..errors import ApiError
from ..scam import Assessment, InvalidImageError, assess, normalize_image

router = APIRouter(prefix="/api", tags=["messages"])


@router.post("/messages")
def check_message(image: UploadFile, reader: ReaderDep) -> Assessment:
    """Explain a screenshot, and say whether it looks like a scam. Nothing is stored."""
    try:
        jpeg = normalize_image(image.file.read())
    except InvalidImageError as error:
        raise ApiError(422, "invalid_image") from error
    return assess(reader, jpeg)
