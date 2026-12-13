from datetime import date
from sqlalchemy import func, and_
from sqlalchemy.orm import Session

from app.models.expense import Expense
from app.models.category import Category


def get_dashboard_summary(
    db: Session,
    user_id: int,
    start_date: date | None = None,
    end_date: date | None = None
):
    filters = [Expense.user_id == user_id]

    if start_date is not None:
        filters.append(Expense.expense_date >= start_date)

    if end_date is not None:
        filters.append(Expense.expense_date <= end_date)

    # 1. Total spending and expense count
    total, count = (
        db.query(
            func.coalesce(func.sum(Expense.amount), 0),
            func.count(Expense.id)
        )
        .filter(*filters)
        .one()
    )

    # 2. Spending grouped by category
    category_label = func.coalesce(
        Category.name, "Uncategorised"
    )

    category_rows = (
        db.query(
            category_label.label("category"),
            func.sum(Expense.amount).label("total")
        )
        .outerjoin(
            Category,
            and_(
                Expense.category_id == Category.id,
                Category.user_id == Expense.user_id
            )
        )
        .filter(*filters)
        .group_by(category_label)
        .order_by(func.sum(Expense.amount).desc())
        .all()
    )

    # 3. Monthly spending trend
    month_label = func.to_char(
        func.date_trunc("month", Expense.expense_date),
        "YYYY-MM"
    )

    monthly_rows = (
        db.query(
            month_label.label("month"),
            func.sum(Expense.amount).label("total")
        )
        .filter(*filters)
        .group_by(month_label)
        .order_by(month_label)
        .all()
    )

    return {
        "total_spending": total,
        "expense_count": count,
        "category_breakdown": [
            {"category": row.category, "total": row.total}
            for row in category_rows
        ],
        "monthly_trend": [
            {"month": row.month, "total": row.total}
            for row in monthly_rows
        ],
        "top_category": (
            category_rows[0].category if category_rows else None
        )
    }


from sqlalchemy import func, and_

from app.models.expense import Expense
from app.models.category import Category


def get_monthly_spending_data(
    db,
    user_id: int,
    start_date,
    end_date
):
    filters = [
        Expense.user_id == user_id,
        Expense.expense_date >= start_date,
        Expense.expense_date < end_date
    ]

    total, count = (
        db.query(
            func.coalesce(func.sum(Expense.amount), 0),
            func.count(Expense.id)
        )
        .filter(*filters)
        .one()
    )

    category_label = func.coalesce(
        Category.name,
        "Uncategorised"
    )

    category_rows = (
        db.query(
            category_label.label("category"),
            func.sum(Expense.amount).label("total")
        )
        .outerjoin(
            Category,
            and_(
                Expense.category_id == Category.id,
                Category.user_id == Expense.user_id
            )
        )
        .filter(*filters)
        .group_by(category_label)
        .order_by(func.sum(Expense.amount).desc())
        .all()
    )

    return {
        "total_spending": total,
        "expense_count": count,
        "category_breakdown": [
            {
                "category": row.category,
                "total": row.total
            }
            for row in category_rows
        ]
    }
