from email_assistant.chains.analysis_chain import analyze_email
from email_assistant.chains.reply_chain import generate_reply
from email_assistant.core.guardrails import (
    validate_generated_reply,
    validate_incoming_email,
)
from email_assistant.models.analysis import EmailAnalysis, EmailCategory, Urgency
from email_assistant.models.email import IncomingEmail
from email_assistant.models.response import ProcessedEmailResponse

HUMAN_REVIEW_KEYWORDS = (
    "refund",
    "duplicate payment",
    "charged twice",
    "double charged",
    "unauthorized charge",
    "payment dispute",
    "chargeback",
    "payment fraud",
    "fraud",
    "lawyer",
    "attorney",
    "lawsuit",
    "legal action",
    "data breach",
    "privacy",
    "security breach",
    "unauthorized access",
    "account compromised",
    "hacked",
)


def requires_human_review(
    email: IncomingEmail,
    analysis: EmailAnalysis,
) -> bool:
    email_content = f"{email.subject}\n{email.body}".casefold()

    if analysis.category == EmailCategory.REFUND:
        return True

    if analysis.urgency == Urgency.HIGH:
        return True

    return any(keyword in email_content for keyword in HUMAN_REVIEW_KEYWORDS)


def process_email(email: IncomingEmail) -> ProcessedEmailResponse:
    validate_incoming_email(email)
    analysis = analyze_email(email)

    reply = generate_reply(
        email=email,
        analysis=analysis,
    )
    validate_generated_reply(reply)
    human_review_required = reply.needs_human_review or requires_human_review(
        email, analysis
    )

    reply = reply.model_copy(
        update={
            "needs_human_review": human_review_required,
        }
    )

    return ProcessedEmailResponse(
        email=email,
        analysis=analysis,
        reply=reply,
    )
