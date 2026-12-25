from typing import Literal

from pydantic import BaseModel

from email_assistant.models.email import IncomingEmail


class EmailProcessRequest(IncomingEmail):
    """Request schema for processing a customer email."""


class HealthResponse(BaseModel):
    status: Literal["healthy"]
    version: str
