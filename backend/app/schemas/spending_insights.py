
from pydantic import BaseModel, Field


class SpendingInsight(BaseModel):
    title: str = Field(
        description="Short heading for the spending insight"
    )

    observation: str = Field(
        description="What the spending data reveals"
    )

    recommendation: str = Field(
        description="A practical suggestion based on the observation"
    )

    priority: str = Field(
        description="low, medium, or high"
    )


class SpendingInsightsResponse(BaseModel):
    insights: list[SpendingInsight]
