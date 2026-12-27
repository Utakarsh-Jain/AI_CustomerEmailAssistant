from fastapi import APIRouter

from email_assistant.api.routes.get_routes import (
    router as get_router,
)
from email_assistant.api.routes.post_routes import (
    router as post_router,
)

router = APIRouter()

router.include_router(get_router)
router.include_router(post_router)
