import base64
from pathlib import Path
from typing import Literal, Protocol

import anthropic
from anthropic.types import ImageBlockParam
from pydantic import BaseModel

from .images import split_tall_image

MODEL = "claude-haiku-5-5"
PROMPT = Path(__file__).with_name("prompt.md").read_text(encoding="utf-8")


class Reason(BaseModel):
    ko: str
    en: str


class Reading(BaseModel):
    """What Claude returns. It fills in the fields in order, so it explains before it decides."""

    is_message: bool
    transcript: str
    summary: str
    reasons: list[Reason]
    verdict: Literal["scam", "unsure", "ordinary"]


class ReaderError(Exception):
    """Claude gave no usable answer."""


class Reader(Protocol):
    def read_image(self, jpeg: bytes) -> Reading: ...


class ClaudeReader:
    def __init__(self, client: anthropic.Anthropic):
        self._client = client

    def read_image(self, jpeg: bytes) -> Reading:
        pieces = [_image_block(piece) for piece in split_tall_image(jpeg)]
        note = "One screenshot, cut into overlapping pieces if it is long."
        try:
            response = self._client.messages.parse(
                model=MODEL,
                max_tokens=4000,
                system=PROMPT,
                messages=[{"role": "user", "content": [*pieces, {"type": "text", "text": note}]}],
                output_format=Reading,
            )
        except (anthropic.APIError, ValueError) as error:
            raise ReaderError(type(error).__name__) from error
        if response.stop_reason != "end_turn" or response.parsed_output is None:
            raise ReaderError(f"stop_reason={response.stop_reason}")
        return response.parsed_output


def _image_block(jpeg: bytes) -> ImageBlockParam:
    data = base64.b64encode(jpeg).decode()
    return {
        "type": "image",
        "source": {"type": "base64", "media_type": "image/jpeg", "data": data},
    }
