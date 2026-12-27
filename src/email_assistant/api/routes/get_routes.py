from fastapi import APIRouter

from email_assistant.api.schemas import HealthResponse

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
