
from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.repositories import expense_repository


def create_expense(db: Session, expense_data: dict, current_user):
    expense_data["user_id"] = current_user.id

    return expense_repository.create_expense(
        db,
        expense_data
    )


def get_user_expenses(db: Session, current_user):
    return expense_repository.get_user_expenses(
        db,
        current_user.id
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

