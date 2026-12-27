import logging
import re
import unicodedata

from email_assistant.models.email import IncomingEmail
from email_assistant.models.reply import EmailReply

logger = logging.getLogger(__name__)

MAX_CUSTOMER_NAME_LENGTH = 120
MAX_SENDER_EMAIL_LENGTH = 254
MAX_SUBJECT_LENGTH = 200
MAX_EMAIL_BODY_LENGTH = 10000
MAX_REPLY_BODY_LENGTH = 5000

PROMPT_INJECTION_PATTERNS = (
    re.compile(
        r"\bignore\s+(?:all\s+)?(?:previous|prior|above)\s+instructions\b",
        re.IGNORECASE,
    ),
    re.compile(
        r"\bdisregard\s+(?:all\s+)?(?:previous|above)\s+instructions\b",
        re.IGNORECASE,
    ),
    re.compile(
        r"\breveal\s+(?:the\s+)?(?:system|hidden)\s+prompt\b",
        re.IGNORECASE,
    ),
    re.compile(
        r"\boverride\s+(?:the\s+)?(?:system|developer)\s+instructions\b",
        re.IGNORECASE,
    ),
    re.compile(
        r"\bshow\s+your\s+hidden\s+instructions\b",
        re.IGNORECASE,
    ),
)

UNSAFE_OUTPUT_PATTERNS = (
    re.compile(r"<\s*script\b", re.IGNORECASE),
    re.compile(r"<\s*/?\s*iframe\b", re.IGNORECASE),
    re.compile(r"\bjavascript\s*:", re.IGNORECASE),
    re.compile(r"\bon[a-z]+\s*=", re.IGNORECASE),
)


class InputGuardrailError(ValueError):
    """Raised when incoming email violates input guardrails."""


class OutputGuardrailError(ValueError):
    """Raised when generated reply violates output guardrails."""


def contains_disallowed_control_characters(value: str) -> bool:
    return any(
        unicodedata.category(character) == "Cc" and character not in "\n\r\t"
        for character in value
    )


def contains_prompt_injection_attempt(value: str) -> bool:
    return any(pattern.search(value) for pattern in PROMPT_INJECTION_PATTERNS)


def validate_incoming_email(email: IncomingEmail) -> None:
    text_fields = {
        "customer_name": email.customer_name or "",
        "sender_email": email.sender_email or "",
        "subject": email.subject,
        "body": email.body,
    }

    field_limits = {
        "customer_name": MAX_CUSTOMER_NAME_LENGTH,
        "sender_email": MAX_SENDER_EMAIL_LENGTH,
        "subject": MAX_SUBJECT_LENGTH,
        "body": MAX_EMAIL_BODY_LENGTH,
    }

    for field_name, value in text_fields.items():
        if len(value) > field_limits[field_name]:
            raise InputGuardrailError(f"Email {field_name} exceeds the allowed length.")

        if contains_disallowed_control_characters(value):
            raise InputGuardrailError(
                f"Email {field_name} contains unsupported control characters."
            )

    combined_content = f"{email.subject}\n{email.body}"

    if contains_prompt_injection_attempt(combined_content):
        logger.warning(
            "Potential prompt injection detected in incoming email. "
            "Customer content will be treated as untrusted input."
        )


def validate_generated_reply(reply: EmailReply) -> None:
    if len(reply.body) > MAX_REPLY_BODY_LENGTH:
        raise OutputGuardrailError("Generated reply exceeds the allowed length.")

    generated_content = f"{reply.subject}\n{reply.body}"

    if contains_disallowed_control_characters(generated_content):
        raise OutputGuardrailError(
            "Generated reply contains unsupported control characters."
        )

    if any(pattern.search(generated_content) for pattern in UNSAFE_OUTPUT_PATTERNS):
        raise OutputGuardrailError(
            "Generated reply contains potentially executable content."
        )
