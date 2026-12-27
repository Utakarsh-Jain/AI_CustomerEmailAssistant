import logging
from typing import Any

from fastapi import FastAPI, Request
from fastapi.encoders import jsonable_encoder
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from email_assistant.chains.retry import LLMOutputValidationError
from email_assistant.core.guardrails import (
    InputGuardrailError,
    OutputGuardrailError,
)
from email_assistant.utils.token_limiter import TokenLimitExceededError

logger = logging.getLogger(__name__)


def create_error_response(
    request: Request,
    error: str,
    message: str,
    status_code: int,
    details: Any = None,
) -> JSONResponse:
    content: dict[str, Any] = {
        "error": error,
        "message": message,
        "path": request.url.path,
    }

    if details is not None:
        content["details"] = jsonable_encoder(details)

    return JSONResponse(
        status_code=status_code,
        content=content,
    )


async def handle_request_validation_error(
    request: Request,
    exc: Exception,
) -> JSONResponse:
    if not isinstance(exc, RequestValidationError):
        raise exc
    logger.warning(
        "Request validation failed: %s",
        request.url.path,
    )

    sanitized_details = [
        {
            "location": list(error.get("loc", ())),
            "message": str(error.get("msg", "Invalid input")),
            "type": str(error.get("type", "validation_error")),
        }
        for error in exc.errors()
    ]

    return create_error_response(
        request=request,
        error="request_validation_error",
        message="Request body validation failed.",
        status_code=422,
        details=sanitized_details,
    )


async def handle_input_guardrail_error(
    request: Request,
    exc: Exception,
) -> JSONResponse:
    if not isinstance(exc, InputGuardrailError):
        raise exc
    logger.warning(
        "Input guardrail rejected request: %s",
        exc,
    )

    return create_error_response(
        request=request,
        error="input_guardrail_error",
        message=str(exc),
        status_code=422,
    )


async def handle_output_guardrail_error(
    request: Request,
    exc: Exception,
) -> JSONResponse:
    if not isinstance(exc, OutputGuardrailError):
        raise exc
    logger.warning(
        "Generated reply failed output guardrails: %s",
        exc,
    )

    return create_error_response(
        request=request,
        error="output_guardrail_error",
        message="Generated reply failed safety validation.",
        status_code=502,
    )


async def handle_token_limit_error(
    request: Request,
    exc: Exception,
) -> JSONResponse:
    if not isinstance(exc, TokenLimitExceededError):
        raise exc
    logger.warning("Token limit exceeded: %s", exc)

    return create_error_response(
        request=request,
        error="token_limit_exceeded",
        message=str(exc),
        status_code=413,
    )


async def handle_llm_validation_error(
    request: Request,
    exc: Exception,
) -> JSONResponse:
    if not isinstance(exc, LLMOutputValidationError):
        raise exc
    logger.warning("LLM output validation failed: %s", exc)

    return create_error_response(
        request=request,
        error="llm_validation_error",
        message=(
            "The AI model could not generate valid structured " "output after retrying."
        ),
        status_code=502,
    )


async def handle_http_exception(
    request: Request,
    exc: Exception,
) -> JSONResponse:
    if not isinstance(exc, StarletteHTTPException):
        raise exc
    message = (
        exc.detail
        if isinstance(exc.detail, str)
        else "The request could not be completed."
    )

    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": "http_error",
            "message": message,
            "path": request.url.path,
        },
        headers=exc.headers,
    )


async def handle_unexpected_exception(
    request: Request,
    exc: Exception,
) -> JSONResponse:
    logger.error(
        "Unexpected application error at %s",
        request.url.path,
        exc_info=(type(exc), exc, exc.__traceback__),
    )

    return create_error_response(
        request=request,
        error="internal_server_error",
        message="An unexpected server error occurred.",
        status_code=500,
    )


def register_exception_handlers(app: FastAPI) -> None:
    app.add_exception_handler(
        RequestValidationError,
        handle_request_validation_error,
    )

    app.add_exception_handler(
        InputGuardrailError,
        handle_input_guardrail_error,
    )

    app.add_exception_handler(
        OutputGuardrailError,
        handle_output_guardrail_error,
    )

    app.add_exception_handler(
        TokenLimitExceededError,
        handle_token_limit_error,
    )

    app.add_exception_handler(
        LLMOutputValidationError,
        handle_llm_validation_error,
    )

    app.add_exception_handler(
        StarletteHTTPException,
        handle_http_exception,
    )

    app.add_exception_handler(
        Exception,
        handle_unexpected_exception,
    )
