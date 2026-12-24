from enum import Enum

from pydantic import BaseModel, ConfigDict, Field


class EmailCategory(str, Enum):
    BILLING = "billing"
    TECHNICAL = "technical"
    REFUND = "refund"
    FEATURE_REQUEST = "feature_request"
    GENERAL = "general"


class Sentiment(str, Enum):
    POSITIVE = "positive"
    NEUTRAL = "neutral"
    NEGATIVE = "negative"


class Urgency(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class EmailAnalysis(BaseModel):
    model_config = ConfigDict(extra="forbid")

    category: EmailCategory
    sentiment: Sentiment
    urgency: Urgency
    summary: str = Field(min_length=1, max_length=300)
    key_details: list[str] = Field(
        min_length=1,
        max_length=20,
    )
