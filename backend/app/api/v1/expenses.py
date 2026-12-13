
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_user

from app.schemas.expense import ExpenseCreate, ExpenseResponse, ExpenseUpdate, BulkExpenseCreate
from app.services.expense_service import create_expense, get_expense_by_id, get_user_expenses, update_expense, delete_expense, create_bulk_expenses as bulk_create_expenses

from datetime import date
from typing import List

router = APIRouter(prefix="/expenses", tags=["Expenses"])


@router.post(
    "",
    response_model=ExpenseResponse,
    status_code=status.HTTP_201_CREATED
)
def add_expense(
    expense_data: ExpenseCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return create_expense(
        db,
        expense_data.model_dump(),
        current_user
    )


@router.get("", response_model=list[ExpenseResponse])
def get_expenses(
    start_date: date | None = None,
    end_date: date | None = None,
    category_id: int | None = None,
    payment_method: str | None = None,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):


    return get_user_expenses(
        db,
        current_user,
        start_date,
        end_date,
        category_id,
        payment_method
    )

@router.patch("/{expense_id}", response_model=ExpenseResponse)
def edit_expense(
    expense_id: int,
    expense_data: ExpenseUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    update_data = expense_data.model_dump(exclude_unset=True)

    return update_expense(
        db,
        expense_id,
        update_data,
        current_user
    )


@router.delete("/{expense_id}", status_code=204)
def remove_expense(
    expense_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    delete_expense(db, expense_id, current_user)

@router.post(
    "/bulk",
    response_model=list[ExpenseResponse],
    status_code=status.HTTP_201_CREATED
)
def create_bulk_expenses(
    bulk_data: BulkExpenseCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    expenses_data = [
        expense.model_dump()
        for expense in bulk_data.expenses
    ]

    return bulk_create_expenses(
        db, expenses_data, current_user
    )