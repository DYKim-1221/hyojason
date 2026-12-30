"""The app with a scripted reader in place of Claude, for the browser tests in web/e2e."""

import time

import uvicorn

from hyojason.main import create_app
from hyojason.scam import Reading, Reason

SCAM = Reading(
    is_message=True,
    transcript="USPS: Your package is on hold due to an incomplete address. "
    "Update it within 24 hours: usps-help.example.top",
    summary="주소가 덜 적혀서 택배를 못 보낸다고 해요. 24시간 안에 링크를 눌러 고치라고 해요.",
    reasons=[
        Reason(
            ko="우체국은 문자로 주소를 고치라고 하지 않아요.",
            en="USPS doesn't ask you to fix an address by text.",
        ),
        Reason(ko="급하다고 재촉해요.", en="It rushes you."),
    ],
    verdict="scam",
)


class ScriptedReader:
    def read_image(self, jpeg: bytes) -> Reading:  # noqa: ARG002
        time.sleep(1)
        return SCAM


if __name__ == "__main__":
    uvicorn.run(create_app(reader=ScriptedReader()), port=8010, log_level="warning")
