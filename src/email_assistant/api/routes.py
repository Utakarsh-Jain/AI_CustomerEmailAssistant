from fastapi import APIRouter, HTTPException

from email_assistant.api.schemas import (
    EmailProcessRequest,
    HealthResponse,
)
from email_assistant.chains.retry import LLMOutputValidationError
from email_assistant.models.response import ProcessedEmailResponse
from email_assistant.services.email_service import process_email

router = APIRouter()


@router.get(
    "/health",
    response_model=HealthResponse,
    tags=["Health"],
)
def health_check() -> HealthResponse:
    return HealthResponse(
        status="healthy",
        version="0.1.0",
    )


@router.post(
    "/api/v1/emails/process",
    response_model=ProcessedEmailResponse,
    tags=["Emails"],
)
def process_customer_email(
    request: EmailProcessRequest,
) -> ProcessedEmailResponse:
    try:
        return process_email(request)

    except LLMOutputValidationError as exc:
        raise HTTPException(
            status_code=502,
            detail=(
                "The AI model could not generate valid structured "
                "output after retrying."
            ),
        ) from exc
