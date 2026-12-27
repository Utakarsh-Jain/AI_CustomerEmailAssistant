from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator


class IncomingEmail(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )

    customer_name: str | None = Field(
        default=None,
        min_length=1,
        max_length=120,
    )

    sender_email: EmailStr | None = None

    subject: str = Field(
        min_length=1,
        max_length=200,
    )

    body: str = Field(
        min_length=1,
        max_length=10000,
    )

    @field_validator("sender_email", mode="before")
    @classmethod
    def normalize_empty_email(cls, value: object) -> object:
        if isinstance(value, str) and not value.strip():
            return None

        return value
