from email_assistant.chains.analysis_chain import analyze_email
from email_assistant.chains.reply_chain import generate_reply
from email_assistant.models.email import IncomingEmail
from email_assistant.models.response import ProcessedEmailResponse


def process_email(email: IncomingEmail) -> ProcessedEmailResponse:
    analysis = analyze_email(email)

    reply = generate_reply(
        email=email,
        analysis=analysis,
    )

    return ProcessedEmailResponse(
        email=email,
        analysis=analysis,
        reply=reply,
    )
