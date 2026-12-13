
from datetime import date, datetime
from decimal import Decimal

from pydantic import BaseModel, Field, ConfigDict


class ExpenseCreate(BaseModel):
    description: str = Field(min_length=1, max_length=500)
    amount: Decimal = Field(gt=0, max_digits=12, decimal_places=2)
    expense_date: date
    payment_method: str = Field(min_length=1, max_length=30)


class ExpenseResponse(BaseModel):
    id: int
    description: str
    amount: Decimal
    expense_date: date
    payment_method: str
    category_id: int | None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)

class ExpenseUpdate(BaseModel):
    description: str | None = Field(default=None, min_length=1, max_length=500)
    amount: Decimal | None = Field(default=None, gt=0, max_digits=12, decimal_places=2)
    expense_date: date | None = None
    payment_method: str | None = Field(default=None, min_length=1, max_length=30)
    category_id: int | None = None

    
class BulkExpenseCreate(BaseModel):
    expenses: list[ExpenseCreate] = Field(
        min_length=1,
        max_length=100
    )