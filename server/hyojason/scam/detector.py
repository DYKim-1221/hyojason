"""Decide what to tell a parent about a message."""

import enum
import logging
from dataclasses import dataclass

from .reader import Reader, ReaderError, Reading, Reason

MAX_REASONS = 3

log = logging.getLogger(__name__)


class Verdict(enum.StrEnum):
    SCAM = "scam"
    UNSURE = "unsure"
    ORDINARY = "ordinary"
    UNREAD = "unread"


@dataclass(frozen=True)
class Assessment:
    verdict: Verdict
    summary: str
    reasons: list[Reason]


def assess(reader: Reader | None, image: bytes) -> Assessment:
    """Assess a JPEG screenshot."""
    reading = _read(reader, image) if reader else None
    if reading is None:
        return Assessment(Verdict.UNREAD, "", [])
    verdict = Verdict(reading.verdict)
    reasons = [] if verdict == Verdict.ORDINARY else reading.reasons[:MAX_REASONS]
    return Assessment(verdict, reading.summary, reasons)


def _read(reader: Reader, image: bytes) -> Reading | None:
    try:
        reading = reader.read_image(image)
    except ReaderError as error:
        log.warning("Claude could not read a message: %s", error)
        return None
    return reading if reading.is_message else None
