from decimal import Decimal
from pydantic import BaseModel


class CategoryBreakdown(BaseModel):
    category: str
    total: Decimal


class MonthlyTrend(BaseModel):
    month: str
    total: Decimal


class DashboardResponse(BaseModel):
    total_spending: Decimal
    expense_count: int
    category_breakdown: list[CategoryBreakdown]
    monthly_trend: list[MonthlyTrend]
    top_category: str | None