from fastapi import APIRouter, HTTPException

from email_assistant.api.schemas import (
    EmailProcessRequest,
)
from email_assistant.chains.retry import LLMOutputValidationError
from email_assistant.core.guardrails import (
    InputGuardrailError,
    OutputGuardrailError,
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
)
def process_customer_email(
    request: EmailProcessRequest,
) -> ProcessedEmailResponse:
    try:
        return process_email_service(request)

    except LLMOutputValidationError as exc:
        raise HTTPException(
            status_code=502,
            detail=(
                "The AI model could not generate valid structured "
                "output after retrying."
            ),
        ) from exc
    except InputGuardrailError as exc:
        raise HTTPException(
            status_code=422,
            detail=str(exc),
        ) from exc

    except OutputGuardrailError as exc:
        raise HTTPException(
            status_code=502,
            detail="Generated reply failed safety validation.",
        ) from exc
