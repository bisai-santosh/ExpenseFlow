from datetime import date
from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.repositories import dashboard_repository

def get_dashboard_summary(
    db: Session,
    current_user,
    start_date: date | None = None,
    end_date: date | None = None
):
    if start_date and end_date and start_date > end_date:
        raise HTTPException(
            status_code=422,
            detail="Start date cannot be after end date"
        )

    return dashboard_repository.get_dashboard_summary(
        db,
        current_user.id,
        start_date,
        end_date
    )