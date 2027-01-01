"""Decide what to tell a parent about a message.

Claude judges the message. The rules can only raise an "ordinary" verdict to "unsure", because
Claude can be fooled by text written to fool it, and no list of rules is complete enough to call
something a scam.
"""

import enum
import logging
from dataclasses import dataclass

from .reader import Reader, ReaderError, Reading, Reason
from .rules import find_red_flags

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
    red_flags = find_red_flags(reading.transcript)
    verdict = Verdict(reading.verdict)
    reasons = red_flags
    if verdict != Verdict.ORDINARY:
        reasons = red_flags + reading.reasons
    elif red_flags:
        verdict = Verdict.UNSURE
    return Assessment(verdict, reading.summary, reasons[:MAX_REASONS])


def _read(reader: Reader, image: bytes) -> Reading | None:
    try:
        reading = reader.read_image(image)
    except ReaderError as error:
        log.warning("Claude could not read a message: %s", error)
        return None
    return reading if reading.is_message else None
