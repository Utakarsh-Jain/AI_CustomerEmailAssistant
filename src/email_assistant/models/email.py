from pydantic import BaseModel, ConfigDict, Field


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
    sender_email: str | None = Field(
        default=None,
        min_length=3,
        max_length=254,
    )
    subject: str = Field(
        min_length=1,
        max_length=200,
    )
    body: str = Field(
        min_length=1,
        max_length=10000,
    )
