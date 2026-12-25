from functools import lru_cache
from typing import Any

from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.runnables import Runnable

from email_assistant.llm.provider import get_llm
from email_assistant.models.analysis import EmailAnalysis
from email_assistant.models.email import IncomingEmail
from email_assistant.prompts.analysis_prompts import build_analysis_prompt


@lru_cache(maxsize=1)
def get_analysis_chain() -> Runnable[Any, EmailAnalysis]:
    parser: PydanticOutputParser[EmailAnalysis] = PydanticOutputParser(
        pydantic_object=EmailAnalysis,
    )

    prompt = build_analysis_prompt(
        format_instructions=parser.get_format_instructions(),
    )

    analysis_chain = prompt | get_llm() | parser

    return analysis_chain


def analyze_email(email: IncomingEmail) -> EmailAnalysis:
    chain = get_analysis_chain()

    analysis = chain.invoke(
        {
            "customer_name": email.customer_name or "Not provided",
            "subject": email.subject,
            "body": email.body,
        }
    )

    return analysis
