import io
from concurrent.futures import ThreadPoolExecutor

from PIL import Image, ImageOps

MAX_PIXELS = 25_000_000
MAX_SIZE = (1600, 8000)

# Claude shrinks larger images, which makes the text of a scrolling screenshot unreadable.
PIECE_WIDTH, PIECE_HEIGHT = 720, 1560
PIECE_OVERLAP = 80
TALL_RATIO = 2.4

# Decoding one photo can take 100 MB, so photos are processed one at a time.
_worker = ThreadPoolExecutor(max_workers=1, thread_name_prefix="images")


class InvalidImageError(Exception):
    pass


def normalize_image(raw: bytes) -> bytes:
    """Return an upright JPEG of limited size, without metadata such as the location."""
    return _worker.submit(_normalize, raw).result()


def split_tall_image(jpeg: bytes) -> list[bytes]:
    return _worker.submit(_split, jpeg).result()


def _normalize(raw: bytes) -> bytes:
    try:
        with Image.open(io.BytesIO(raw)) as source:
            if source.width * source.height > MAX_PIXELS:
                raise InvalidImageError("too many pixels")
            image: Image.Image = source if source.mode == "RGB" else source.convert("RGB")
            image.thumbnail(MAX_SIZE)
            return _to_jpeg(ImageOps.exif_transpose(image))
    except (OSError, SyntaxError, ValueError, Image.DecompressionBombError) as error:
        raise InvalidImageError(type(error).__name__) from error


def _split(jpeg: bytes) -> list[bytes]:
    image: Image.Image = Image.open(io.BytesIO(jpeg))
    if image.height <= image.width * TALL_RATIO:
        image.thumbnail((PIECE_HEIGHT, PIECE_HEIGHT))
        return [_to_jpeg(image)]
    if image.width > PIECE_WIDTH:
        image = image.resize((PIECE_WIDTH, round(image.height * PIECE_WIDTH / image.width)))
    tops = range(0, image.height - PIECE_OVERLAP, PIECE_HEIGHT - PIECE_OVERLAP)
    return [
        _to_jpeg(image.crop((0, top, image.width, min(top + PIECE_HEIGHT, image.height))))
        for top in tops
    ]


def _to_jpeg(image: Image.Image) -> bytes:
    buffer = io.BytesIO()
    image.save(buffer, "JPEG", quality=88)
    return buffer.getvalue()
