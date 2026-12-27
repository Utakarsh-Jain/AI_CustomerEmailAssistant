from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class ConfigurationError(RuntimeError):
    """Raised when required application configuration is missing."""


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    gemini_api_key: SecretStr | None = None
    llm_model: str = "gemini-3.1-flash-lite"
    llm_max_retries: int = 2
    llm_timeout: float = 60.0
    llm_max_input_tokens: int = Field(
        default=6000,
        gt=0,
    )

    llm_max_output_tokens: int = Field(
        default=1500,
        gt=0,
    )


settings = Settings()
