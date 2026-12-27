from functools import lru_cache

from langchain_google_genai import ChatGoogleGenerativeAI

from email_assistant.config import ConfigurationError, settings


@lru_cache(maxsize=1)
def get_llm() -> ChatGoogleGenerativeAI:
    if settings.gemini_api_key is None:
        raise ConfigurationError(
            "GEMINI_API_KEY is not set. Add it to a .env file "
            "(see .env.example) or set it as an environment variable."
        )

    return ChatGoogleGenerativeAI(
        model=settings.llm_model,
        api_key=settings.gemini_api_key.get_secret_value(),
        max_retries=settings.llm_max_retries,
        max_output_tokens=settings.llm_max_output_tokens,
    )
