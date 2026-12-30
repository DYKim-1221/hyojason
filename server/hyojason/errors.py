from typing import Literal

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel

ErrorCode = Literal["invalid_input", "invalid_image"]


class ErrorBody(BaseModel):
    """The web app turns the code into a sentence."""

    code: ErrorCode


class ApiError(Exception):
    def __init__(self, status_code: int, code: ErrorCode):
        self.status_code = status_code
        self.code = code


def install_error_handlers(app: FastAPI) -> None:
    @app.exception_handler(ApiError)
    def handle_api_error(_: Request, error: ApiError) -> JSONResponse:
        return JSONResponse(ErrorBody(code=error.code).model_dump(), error.status_code)

    @app.exception_handler(RequestValidationError)
    def handle_invalid_input(_: Request, __: RequestValidationError) -> JSONResponse:
        return JSONResponse(ErrorBody(code="invalid_input").model_dump(), 422)
