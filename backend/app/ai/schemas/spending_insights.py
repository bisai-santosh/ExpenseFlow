from pydantic import BaseModel, Field


class SpendingInsight(BaseModel):
    title: str
    observation: str
    recommendation: str
    priority: str = Field(
        description="low, medium, or high"
    )


class SpendingInsightsResponse(BaseModel):
    insights: list[SpendingInsight]