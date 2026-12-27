from typing import Any, TypeVar, cast

from langchain_core.exceptions import OutputParserException
from langchain_core.language_models import BaseChatModel
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import PromptTemplate
from pydantic import BaseModel

from email_assistant.config import settings
from email_assistant.utils.token_limiter import enforce_token_limit

ModelT = TypeVar("ModelT", bound=BaseModel)


class LLMOutputValidationError(ValueError):
    """Raised when LLM output remains invalid after retry."""


def invoke_with_validation_retry(
    prompt: PromptTemplate,
    llm: BaseChatModel,
    parser: PydanticOutputParser[ModelT],
    inputs: dict[str, Any],
) -> ModelT:
    validation_feedback = ""

    for attempt in range(2):
        prompt_value = prompt.invoke(
            {
                **inputs,
                "validation_feedback": validation_feedback,
            }
        )
        prompt_text = prompt_value.to_string()
        enforce_token_limit(
            text=prompt_text,
            llm=llm,
            max_tokens=settings.llm_max_input_tokens,
        )
        raw_response = llm.invoke(prompt_value)

        try:
            parsed_response = parser.invoke(raw_response)
            return cast(ModelT, parsed_response)
        except OutputParserException as exc:
            if attempt == 1:
                raise LLMOutputValidationError(
                    "LLM returned invalid structured output " "after 2 attempts."
                ) from exc

            validation_feedback = (
                "Your previous response failed JSON parsing "
                "or Pydantic validation.\n"
                f"Validation error: {exc}\n"
                "Correct the validation errors and return "
                "a complete valid JSON response. Follow the "
                "required schema exactly."
            )

    raise LLMOutputValidationError("LLM output validation failed.")
