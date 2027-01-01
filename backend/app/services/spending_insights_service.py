
from datetime import date, timedelta
import time
from datetime import datetime
from zoneinfo import ZoneInfo

from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.repositories import dashboard_repository
from app.ai.services.spending_insights import generate_spending_insights
from app.ai.services.spending_calculations import (
    calculate_spending_changes
)
from app.ai.services.spending_facts import (
    generate_spending_facts
)

from app.ai.services.insight_validation import (
    validate_and_build_insights
)

from app.services.insights_cache_service import (
    build_cache_key,
    get_cached_insights,
    cache_insights
)



def get_spending_insights(db: Session, current_user):

    user_id = current_user.id

    today = datetime.now(ZoneInfo("Asia/Kolkata")).date()
    current_start = today.replace(day=1)
    month = current_start.strftime("%Y-%m")

    # Check Redis cache
    cache_key = build_cache_key(user_id, month)
    cached_insights = get_cached_insights(cache_key)

    if cached_insights is not None:
        print("Cache HIT: Returning cached insights")
        return cached_insights

    print("Cache MISS: Generating new insights")

    # Current month boundaries
    if current_start.month == 12:
        current_end = date(current_start.year + 1, 1, 1)
    else:
        current_end = date(
            current_start.year,
            current_start.month + 1,
            1
        )

    # Previous month boundaries
    previous_end = current_start
    previous_start = (
        previous_end - timedelta(days=1)
    ).replace(day=1)

    # Fetch spending data
    current_data = dashboard_repository.get_monthly_spending_data(
        db,
        user_id,
        current_start,
        current_end
    )

    previous_data = dashboard_repository.get_monthly_spending_data(
        db,
        user_id,
        previous_start,
        previous_end
    )

    if current_data["expense_count"] == 0:
        raise HTTPException(
            status_code=400,
            detail="No expenses found for the current month"
        )

    # Calculate spending changes
    print("Starting spending calculations...")

    
    spending_changes = calculate_spending_changes(
        current_data=current_data,
        previous_data=previous_data
    )

    facts = generate_spending_facts(spending_changes)

    print(f"Generated {len(facts)} verified facts")

    # Release the read-only database transaction
    db.rollback()

    start_time = time.perf_counter()

    try:
        print("Calling Gemini...")

        facts = generate_spending_facts(spending_changes)

        ai_response = generate_spending_insights(facts)

        result = validate_and_build_insights(
            facts=facts,
            ai_response=ai_response
        )
        elapsed = time.perf_counter() - start_time

        print(f"AI insights completed in {elapsed:.2f}s")
        print(f"Validated {len(result.insights)} insights")

    except Exception as exc:

        print(f"AI insights failed: {exc}")

        raise HTTPException(
            status_code=503,
            detail="Unable to generate spending insights right now"
        ) from exc

    cache_insights(cache_key, result)

    return result

