from functools import lru_cache
from typing import Any

from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.runnables import Runnable, RunnableLambda

from email_assistant.chains.retry import invoke_with_validation_retry
from email_assistant.llm.provider import get_llm
from email_assistant.models.analysis import EmailAnalysis
from email_assistant.models.email import IncomingEmail
from email_assistant.prompts.analysis_prompt import build_analysis_prompt


@lru_cache(maxsize=1)
def get_analysis_chain() -> Runnable[Any, EmailAnalysis]:
    parser: PydanticOutputParser[EmailAnalysis] = PydanticOutputParser(
        pydantic_object=EmailAnalysis,
    )

    prompt = build_analysis_prompt(
        format_instructions=parser.get_format_instructions(),
    )

    def run_analysis(inputs: dict[str, Any]) -> EmailAnalysis:
        return invoke_with_validation_retry(
            prompt=prompt,
            llm=get_llm(),
            parser=parser,
            inputs=inputs,
        )

    return RunnableLambda(run_analysis)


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
