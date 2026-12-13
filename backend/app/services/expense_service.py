
from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.repositories import expense_repository
from app.services.expense_categorization_service import categorize_expense
from app.services.bulk_expense_categorization_service import (
    categorize_expenses
)

def create_expense(db: Session, expense_data: dict, current_user):

    try:
        # Set ownership using the authenticated user
        expense_data["user_id"] = current_user.id

        # Get AI category suggestion
        category_id = categorize_expense(
            db=db,
            user_id=current_user.id,
            description=expense_data["description"]
        )

        # Assign category returned by our business logic
        expense_data["category_id"] = category_id

        # Save expense
        return expense_repository.create_expense(
            db,
            expense_data
        )

    except Exception:
        db.rollback()
        raise

def get_user_expenses(
    db: Session,
    current_user,
    start_date=None,
    end_date=None,
    category_id=None,
    payment_method=None
):

    if start_date and end_date and start_date > end_date:
        raise HTTPException(
            status_code=422,
            detail="Start date cannot be after end date"
        )

    if category_id is not None:
        category = expense_repository.get_user_category(
            db, category_id, current_user.id
        )

        if not category:
            raise HTTPException(
                status_code=404,
                detail="Category not found"
            )

    return expense_repository.get_user_expenses(
        db,
        current_user.id,
        start_date,
        end_date,
        category_id,
        payment_method
    )

def get_expense_by_id(db: Session, expense_id: int, current_user):
    expense = expense_repository.get_expense_by_id(
        db, expense_id, current_user.id
    )

    if not expense:
        raise HTTPException(status_code=404, detail="Expense not found")

    return expense


def update_expense(
    db: Session,
    expense_id: int,
    update_data: dict,
    current_user
):
    expense = expense_repository.get_expense_by_id(
        db, expense_id, current_user.id
    )

    if not expense:
        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    if not update_data:
        raise HTTPException(
            status_code=400,
            detail="No fields provided for update"
        )

    # Only category_id can intentionally be set to null.
    for field, value in update_data.items():
        if field != "category_id" and value is None:
            raise HTTPException(
                status_code=422,
                detail=f"{field} cannot be null"
            )

    # Verify category ownership before assigning it.
    category_id = update_data.get("category_id")

    if category_id is not None:
        category = expense_repository.get_user_category(
            db, category_id, current_user.id
        )

        if not category:
            raise HTTPException(
                status_code=404,
                detail="Category not found"
            )

    return expense_repository.update_expense(
        db, expense, update_data
    )



def delete_expense(db: Session, expense_id: int, current_user):
    expense = expense_repository.get_expense_by_id(
        db,
        expense_id,
        current_user.id
    )

    if not expense:
        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    expense_repository.delete_expense(db, expense)

    return {"message": "Expense deleted successfully"}


def create_bulk_expenses(
    db: Session,
    expenses_data: list[dict],
    current_user
):
    try:
        descriptions = [
            expense["description"]
            for expense in expenses_data
        ]

        category_ids = categorize_expenses(
            db=db,
            user_id=current_user.id,
            descriptions=descriptions
        )

        for expense_data, category_id in zip(
            expenses_data, category_ids
        ):
            expense_data["user_id"] = current_user.id
            expense_data["category_id"] = category_id

        return expense_repository.create_bulk_expenses(
            db,
            expenses_data
        )

    except Exception:
        db.rollback()
        raise