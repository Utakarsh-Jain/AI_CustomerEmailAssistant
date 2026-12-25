from functools import lru_cache
from typing import Any

from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.runnables import Runnable, RunnableLambda

from email_assistant.chains.retry import invoke_with_validation_retry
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

    def run_reply(inputs: dict[str, Any]) -> EmailReply:
        return invoke_with_validation_retry(
            prompt=prompt,
            llm=get_llm(),
            parser=parser,
            inputs=inputs,
        )

    return RunnableLambda(run_reply)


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
