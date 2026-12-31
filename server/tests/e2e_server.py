"""The app with a scripted reader in place of Claude, for the browser tests in web/e2e."""

import time

import uvicorn

from hyojason.main import create_app
from hyojason.scam import Reading, Reason

SCAM = Reading(
    is_message=True,
    transcript="[대한통운] 주소가 정확하지 않아 택배가 보류되었습니다. "
    "24시간 안에 수정해 주세요: cj-help.example.top",
    summary="주소가 덜 적혀서 택배를 못 보낸다고 해요. 24시간 안에 링크를 눌러 고치라고 해요.",
    reasons=[
        Reason(
            ko="모르는 번호로 왔어요.",
            en="It came from an unknown number.",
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
