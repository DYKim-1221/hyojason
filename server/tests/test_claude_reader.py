import io
import json

import anthropic
import httpx2
import pytest
from PIL import Image

from hyojason.scam import ClaudeReader, ReaderError, normalize_image
from hyojason.scam.images import split_tall_image

from .conftest import picture

READING = {
    "is_message": True,
    "transcript": "",
    "summary": "요약",
    "reasons": [{"ko": "이유", "en": "reason"}],
    "verdict": "scam",
}


def claude_reader(body: dict, status: int = 200) -> tuple[ClaudeReader, list[dict]]:
    """The real SDK in front of a fake server, and the list that its requests end up in."""
    requests = []

    def respond(request: httpx2.Request) -> httpx2.Response:
        requests.append(json.loads(request.content or "{}"))
        return httpx2.Response(status, json=body)

    http = httpx2.Client(transport=httpx2.MockTransport(respond))
    client = anthropic.Anthropic(api_key="test", max_retries=0, http_client=http)
    return ClaudeReader(client), requests


def reply(content: object, stop_reason: str = "end_turn") -> dict:
    return {
        "id": "msg",
        "type": "message",
        "role": "assistant",
        "model": "claude",
        "stop_reason": stop_reason,
        "stop_sequence": None,
        "usage": {"input_tokens": 1, "output_tokens": 1},
        "content": [{"type": "text", "text": json.dumps(content)}],
    }


@pytest.mark.parametrize(
    ("size", "pieces"), [((1080, 2340), 1), ((4032, 3024), 1), ((1080, 9000), 4)]
)
def test_tall_screenshots_are_sent_in_pieces(size, pieces):
    reader, requests = claude_reader(reply(READING))
    assert reader.read_image(picture(size, "JPEG")).verdict == "scam"
    content = requests[0]["messages"][0]["content"]
    assert [part["type"] for part in content] == ["image"] * pieces + ["text"]


@pytest.mark.parametrize(
    ("body", "status"),
    [
        (reply("not an object"), 200),
        (reply(READING, "max_tokens"), 200),
        (reply(READING | {"verdict": "maybe"}), 200),
        ({"type": "error", "error": {"type": "overloaded_error", "message": "busy"}}, 529),
    ],
)
def test_every_failure_is_a_reader_error(body, status):
    with pytest.raises(ReaderError):
        claude_reader(body, status)[0].read_image(picture(format="JPEG"))


def test_photos_are_turned_upright_and_lose_their_metadata():
    exif = Image.Exif()
    exif[0x0112] = 6  # rotated by 90 degrees
    exif[0x010F] = "PhoneMaker"
    image = Image.open(io.BytesIO(normalize_image(picture((400, 200), "JPEG", exif=exif))))
    assert image.size == (200, 400)
    assert not image.getexif()


def test_pieces_of_a_tall_screenshot_stay_readable():
    pieces = split_tall_image(normalize_image(picture((1080, 7800))))
    sizes = [Image.open(io.BytesIO(piece)).size for piece in pieces]
    assert {width for width, _ in sizes} == {720}
    assert max(height for _, height in sizes) <= 1560
