
from typing import Literal
from pydantic import BaseModel, Field, ConfigDict


class SpendingInsight(BaseModel):

    model_config = ConfigDict(extra="forbid")

    title: str = Field(
        min_length=1,
        max_length=100
    )

    observation: str = Field(
        min_length=1,
        max_length=500
    )

    recommendation: str = Field(
        min_length=1,
        max_length=500
    )

    priority: Literal["low", "medium", "high"]


class SpendingInsightsResponse(BaseModel):

    model_config = ConfigDict(extra="forbid")

    insights: list[SpendingInsight] = Field(
        min_length=1,
        max_length=5
    )


class AIInsightSuggestion(BaseModel):


    fact_id: str = Field(min_length=1)

    title: str = Field(
        min_length=1,
        max_length=100
    )

    recommendation: str = Field(
        min_length=1,
        max_length=500
    )

    priority: Literal["low", "medium", "high"]


class AIInsightsResponse(BaseModel):


    insights: list[AIInsightSuggestion] = Field(
        min_length=1,
        max_length=5
    )
