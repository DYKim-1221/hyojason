from typing import Annotated

from fastapi import Depends, Request

from .scam import Reader


def get_reader(request: Request) -> Reader | None:
    reader: Reader | None = request.app.state.reader
    return reader


ReaderDep = Annotated[Reader | None, Depends(get_reader)]
