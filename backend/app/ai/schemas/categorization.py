from pydantic import BaseModel, Field


class CategorySuggestion(BaseModel):
    category: str | None
    confidence: float = Field(ge=0, le=1)
    reason: str