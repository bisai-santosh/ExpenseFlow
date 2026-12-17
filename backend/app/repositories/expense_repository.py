
from sqlalchemy.orm import Session
from app.models.expense import Expense

from datetime import datetime
from zoneinfo import ZoneInfo
from datetime import date

def create_expense(db: Session, expense_data: dict):
    expense = Expense(**expense_data)

    db.add(expense)
    db.commit()
    db.refresh(expense)


    return expense

def get_user_expenses(
    db: Session,
    user_id: int,
    start_date: date | None = None,
    end_date: date | None = None,
    category_id: int | None = None,
    payment_method: str | None = None
):
    query = db.query(Expense).filter(
        Expense.user_id == user_id
    )

    if start_date is not None:
        query = query.filter(Expense.expense_date >= start_date)

    if end_date is not None:
        query = query.filter(Expense.expense_date <= end_date)

    if category_id is not None:
        query = query.filter(Expense.category_id == category_id)

    if payment_method:
        query = query.filter(
            Expense.payment_method.ilike(payment_method)
        )
    
    return query.order_by(
        Expense.expense_date.desc(),
        Expense.created_at.desc()
    ).all()

def get_expense_by_id(db: Session, expense_id: int, user_id: int):
    return (
        db.query(Expense)
        .filter(
            Expense.id == expense_id,
            Expense.user_id == user_id
        )
        .first()
    )


def update_expense(db: Session, expense, update_data: dict):
    for field, value in update_data.items():
        setattr(expense, field, value)

    db.commit()
    db.refresh(expense)

    return expense


def get_user_category(db: Session, category_id: int, user_id: int):
    from app.models.category import Category

    return (
        db.query(Category)
        .filter(
            Category.id == category_id,
            Category.user_id == user_id
        )
        .first()
    )

def delete_expense(db: Session, expense):
    db.delete(expense)
    db.commit()

def create_bulk_expenses(db: Session, expenses_data: list[dict]):
    expenses = [
        Expense(**expense_data)
        for expense_data in expenses_data
    ]

    try:
        db.add_all(expenses)
        db.commit()

        for expense in expenses:
            db.refresh(expense)

        return expenses

    except Exception:
        db.rollback()
        raise