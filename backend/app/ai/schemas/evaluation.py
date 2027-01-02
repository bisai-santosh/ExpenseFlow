
from pydantic import BaseModel, Field


class EvaluationScore(BaseModel):

    relevance: int = Field(ge=1, le=5)
    groundedness: int = Field(ge=1, le=5)
    actionability: int = Field(ge=1, le=5)
    clarity: int = Field(ge=1, le=5)

    explanation: str
