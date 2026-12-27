from fastapi import APIRouter

from email_assistant.api.schemas import (
    EmailProcessRequest,
    ErrorResponse,
)
from email_assistant.models.response import ProcessedEmailResponse
from email_assistant.services.email_service import (
    process_email as process_email_service,
)

router = APIRouter()


@router.post(
    "/api/v1/emails/process",
    response_model=ProcessedEmailResponse,
    tags=["Emails"],
    responses={
        413: {
            "model": ErrorResponse,
            "description": "Token limit exceeded.",
        },
        422: {
            "model": ErrorResponse,
            "description": "Request validation or input guardrail error.",
        },
        502: {
            "model": ErrorResponse,
            "description": "AI output validation or safety error.",
        },
        500: {
            "model": ErrorResponse,
            "description": "Unexpected application error.",
        },
    },
)
def process_customer_email(
    request: EmailProcessRequest,
) -> ProcessedEmailResponse:
    return process_email_service(request)
