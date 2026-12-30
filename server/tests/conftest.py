import io

import pytest
from fastapi.testclient import TestClient
from PIL import Image

from hyojason.config import Settings
from hyojason.main import create_app
from hyojason.scam import Reading, Reason


def picture(size: tuple[int, int] = (400, 800), format: str = "PNG", **options: object) -> bytes:
    buffer = io.BytesIO()
    Image.new("RGB", size, "white").save(buffer, format, **options)
    return buffer.getvalue()


class FakeReader:
    """Answers with `self.reading`, or raises it if it is an error."""

    def __init__(self) -> None:
        self.calls = 0
        self.returns("ordinary")

    def returns(self, verdict: str, **changes: object) -> None:
        reason = Reason(ko="AI가 든 이유", en="The AI's reason")
        fields = {
            "is_message": True,
            "transcript": "text in the picture",
            "summary": "무슨 말인지",
            "reasons": [reason],
            "verdict": verdict,
        }
        self.reading: Reading | Exception = Reading.model_validate(fields | changes)

    def read_image(self, jpeg: bytes) -> Reading:  # noqa: ARG002
        self.calls += 1
        if isinstance(self.reading, Exception):
            raise self.reading
        return self.reading


@pytest.fixture
def reader() -> FakeReader:
    return FakeReader()


@pytest.fixture
def app(reader):
    return create_app(Settings(_env_file=None, anthropic_api_key=None), reader)


@pytest.fixture
def browser(app) -> TestClient:
    return TestClient(app)
