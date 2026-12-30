from pathlib import Path

import anthropic
from fastapi import FastAPI

from .api import messages
from .config import Settings
from .errors import ErrorBody, install_error_handlers
from .scam import ClaudeReader, Reader

WEB_BUILD = Path(__file__).parents[2] / "web" / "dist"
MAX_UPLOAD_BYTES = 10 * 1024 * 1024


def create_app(settings: Settings | None = None, reader: Reader | None = None) -> FastAPI:
    app = FastAPI(
        title="Hyojason",
        max_body_size=MAX_UPLOAD_BYTES,
        openapi_url=None,
        responses={"4XX": {"model": ErrorBody}},
    )
    app.state.reader = reader or _create_reader(settings or Settings())

    install_error_handlers(app)
    app.include_router(messages.router)
    app.get("/healthz", include_in_schema=False)(_check_health)
    if WEB_BUILD.exists():
        app.frontend("/", directory=WEB_BUILD)
    return app


def _create_reader(settings: Settings) -> ClaudeReader | None:
    if settings.anthropic_api_key is None:
        return None
    key = settings.anthropic_api_key.get_secret_value()
    return ClaudeReader(anthropic.Anthropic(api_key=key, timeout=30, max_retries=1))


def _check_health() -> dict[str, str]:
    return {"status": "ok"}
