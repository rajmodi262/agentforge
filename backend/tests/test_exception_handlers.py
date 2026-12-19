"""The error handlers must hide details and still return the request id."""

import asyncio
import json
from types import SimpleNamespace

import pytest

from app.middleware.exception_handlers import (
    generic_exception_handler,
    sqlalchemy_exception_handler,
)

REQUEST = SimpleNamespace(state=SimpleNamespace(request_id="abc12345-rest"))


@pytest.mark.parametrize("handler", [generic_exception_handler, sqlalchemy_exception_handler])
def test_details_stay_hidden(handler):
    reply = asyncio.run(handler(REQUEST, Exception("secret table name")))
    assert reply.status_code == 500
    assert json.loads(reply.body)["request_id"] == "abc12345-rest"
    assert b"secret" not in reply.body


def test_error_after_response_started_is_raised():
    with pytest.raises(RuntimeError):
        asyncio.run(generic_exception_handler(REQUEST, RuntimeError("response already started")))
