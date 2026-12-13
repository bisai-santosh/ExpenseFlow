
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_user

from app.services.spending_insights_service import (
    get_spending_insights
)

router = APIRouter(
    prefix="/ai",
    tags=["AI Insights"]
)


@router.get("/spending-insights")
def spending_insights(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return get_spending_insights(
        db=db,
        current_user=current_user
    )
