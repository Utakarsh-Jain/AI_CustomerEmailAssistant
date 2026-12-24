from pydantic import BaseModel, ConfigDict

from email_assistant.models.analysis import EmailAnalysis
from email_assistant.models.email import IncomingEmail
from email_assistant.models.reply import EmailReply


class ProcessedEmailResponse(BaseModel):
    model_config = ConfigDict(extra="forbid")
    email: IncomingEmail
    analysis: EmailAnalysis
    reply: EmailReply
