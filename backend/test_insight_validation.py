
from pydantic import ValidationError
from app.ai.schemas.spending_insights import SpendingInsight

try:
    insight = SpendingInsight(
        title="High fuel spending",
        observation="Fuel expenses increased.",
        recommendation="Review travel expenses.",
        priority="urgent"
    )

    print(insight)

except ValidationError as exc:
    print(exc)
