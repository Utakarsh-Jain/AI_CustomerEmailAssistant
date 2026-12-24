from functools import lru_cache

from langchain_google_genai import ChatGoogleGenerativeAI

from email_assistant.config import settings


@lru_cache(maxsize=1)
def get_llm() -> ChatGoogleGenerativeAI:
    return ChatGoogleGenerativeAI(
        model=settings.llm_model,
        api_key=settings.gemini_api_key.get_secret_value(),
        max_retries=settings.llm_max_retries,
    )
