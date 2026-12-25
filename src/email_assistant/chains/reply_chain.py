from functools import lru_cache
from typing import Any

from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.runnables import Runnable

from email_assistant.llm.provider import get_llm
from email_assistant.models.analysis import EmailAnalysis
from email_assistant.models.email import IncomingEmail
from email_assistant.models.reply import EmailReply
from email_assistant.prompts.reply_prompt import build_reply_prompt


@lru_cache(maxsize=1)
def get_reply_chain() -> Runnable[Any, EmailReply]:
    parser: PydanticOutputParser[EmailReply] = PydanticOutputParser(
        pydantic_object=EmailReply,
    )

    prompt = build_reply_prompt(
        format_instructions=parser.get_format_instructions(),
    )

    reply_chain = prompt | get_llm() | parser

    return reply_chain


def generate_reply(
    email: IncomingEmail,
    analysis: EmailAnalysis,
) -> EmailReply:
    chain = get_reply_chain()

    reply = chain.invoke(
        {
            "customer_name": email.customer_name or "Not provided",
            "original_subject": email.subject,
            "original_body": email.body,
            "analysis": analysis.model_dump_json(indent=2),
        }
    )

    return reply
