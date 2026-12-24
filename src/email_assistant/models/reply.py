from pydantic import BaseModel, ConfigDict, Field


class EmailReply(BaseModel):
    model_config = ConfigDict(extra="forbid")

    subject: str = Field(
        min_length=1,
        max_length=200,
    )
    body: str = Field(
        min_length=1,
        max_length=5000,
    )
    needs_human_review: bool
