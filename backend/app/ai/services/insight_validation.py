
from app.ai.schemas.spending_insights import (
    AIInsightsResponse,
    SpendingInsight,
    SpendingInsightsResponse
)


def validate_and_build_insights(
    facts: list[dict],
    ai_response: AIInsightsResponse
) -> SpendingInsightsResponse:

    facts_lookup = {
        fact["fact_id"]: fact["observation"]
        for fact in facts
    }

    validated_insights = []
    seen_fact_ids = set()

    for insight in ai_response.insights:

        # Reject unknown fact IDs
        if insight.fact_id not in facts_lookup:
            continue

        # Reject duplicate fact IDs
        if insight.fact_id in seen_fact_ids:
            continue

        validated_insights.append(
            SpendingInsight(
                title=insight.title,
                observation=facts_lookup[insight.fact_id],
                recommendation=insight.recommendation,
                priority=insight.priority
            )
        )

        seen_fact_ids.add(insight.fact_id)

    if not validated_insights:
        raise ValueError("No valid AI insights found")

    return SpendingInsightsResponse(
        insights=validated_insights
    )
