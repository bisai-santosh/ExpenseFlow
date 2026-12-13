from datetime import date
from sqlalchemy.orm import Session

from app.models.expense import Expense


def get_expenses_for_export(
    db: Session,
    user_id: int,
    start_date: date | None = None,
    end_date: date | None = None
):
    query = db.query(Expense).filter(
        Expense.user_id == user_id
    )

    if start_date is not None:
        query = query.filter(Expense.expense_date >= start_date)

    if end_date is not None:
        query = query.filter(Expense.expense_date <= end_date)

    return query.order_by(Expense.expense_date.asc()).all()