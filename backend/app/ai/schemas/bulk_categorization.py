from pydantic import BaseModel, Field


class ExpenseCategoryResult(BaseModel):
    expense_index: int = Field(ge=0)
    category: str | None
    confidence: float = Field(ge=0, le=1)
    reason: str


class BulkCategorySuggestion(BaseModel):
    suggestions: list[ExpenseCategoryResult]