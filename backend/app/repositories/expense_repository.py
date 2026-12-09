
from sqlalchemy.orm import Session
from app.models.expense import Expense


def create_expense(db: Session, expense_data: dict):
    expense = Expense(**expense_data)

    db.add(expense)
    db.commit()
    db.refresh(expense)

    return expense


def get_user_expenses(db: Session, user_id: int):
    return (
        db.query(Expense)
        .filter(Expense.user_id == user_id)
        .order_by(
            Expense.expense_date.desc(),
            Expense.created_at.desc()
        )
        .all()
    )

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
