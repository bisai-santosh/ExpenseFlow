
from datetime import date, timedelta
import time

from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.repositories import dashboard_repository
from app.ai.services.spending_insights import generate_spending_insights
from app.ai.services.spending_calculations import (
    calculate_spending_changes
)

def get_spending_insights(db: Session, current_user):

    # Calculate current month boundaries
    today = date.today()
    current_start = today.replace(day=1)

    if current_start.month == 12:
        current_end = date(current_start.year + 1, 1, 1)
    else:
        current_end = date(
            current_start.year,
            current_start.month + 1,
            1
        )

    # Calculate previous month boundaries
    previous_end = current_start
    previous_start = (
        previous_end - timedelta(days=1)
    ).replace(day=1)

    # Fetch current month's spending
    current_data = dashboard_repository.get_monthly_spending_data(
        db,
        current_user.id,
        current_start,
        current_end
    )

    # Fetch previous month's spending
    previous_data = dashboard_repository.get_monthly_spending_data(
        db,
        current_user.id,
        previous_start,
        previous_end
    )
    # Fetch current_data and previous_data first

    print("Starting spending calculations...")
    spending_changes = calculate_spending_changes(
        current_data=current_data,
        previous_data=previous_data
    )
    print("Calculations completed.")

    if current_data["expense_count"] == 0:
        raise HTTPException(
            status_code=400,
            detail="No expenses found for the current month"
        )
    db.rollback()
    print("Database transaction released. Calling Gemini...")

    spending_changes = calculate_spending_changes(
        current_data=current_data,
        previous_data=previous_data
    )

    start_time = time.perf_counter()

    try:
        return generate_spending_insights(
            current_month_data=current_data,
            previous_month_data=previous_data,
            spending_changes=spending_changes
        )
        elapsed = time.perf_counter() - start_time
        print(f"Gemini completed in {elapsed:.2f} seconds")

        return result
    except Exception as exc:
        elapsed = time.perf_counter() - start_time
        print(f"Gemini failed after {elapsed:.2f} seconds: {exc}")
        
        raise HTTPException(
            status_code=503,
            detail="Unable to generate spending insights right now"
        )
