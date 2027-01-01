
import pytest

from app.ai.schemas.spending_insights import (
    AIInsightSuggestion,
    AIInsightsResponse
)

from app.ai.services.insight_validation import (
    validate_and_build_insights
)


@pytest.fixture
def facts():
    return [
        {
            "fact_id": "category_0",
            "observation": "Fuel spending increased by 91.75%."
        },
        {
            "fact_id": "category_1",
            "observation": "Food spending decreased by 94.12%."
        }
    ]


def test_valid_fact_id(facts):

    ai_response = AIInsightsResponse(
        insights=[
            AIInsightSuggestion(
                fact_id="category_0",
                title="Fuel expenses",
                recommendation="Review travel expenses.",
                priority="medium"
            )
        ]
    )

    result = validate_and_build_insights(
        facts=facts,
        ai_response=ai_response
    )

    assert len(result.insights) == 1

    assert result.insights[0].observation == (
        "Fuel spending increased by 91.75%."
    )


def test_invalid_fact_id(facts):

    ai_response = AIInsightsResponse(
        insights=[
            AIInsightSuggestion(
                fact_id="category_99",
                title="Shopping expenses",
                recommendation="Reduce shopping expenses.",
                priority="high"
            )
        ]
    )

    with pytest.raises(
        ValueError,
        match="No valid AI insights found"
    ):
        validate_and_build_insights(
            facts=facts,
            ai_response=ai_response
        )


def test_duplicate_fact_ids(facts):

    suggestion = AIInsightSuggestion(
        fact_id="category_0",
        title="Fuel expenses",
        recommendation="Review travel expenses.",
        priority="medium"
    )

    ai_response = AIInsightsResponse(
        insights=[suggestion, suggestion]
    )

    result = validate_and_build_insights(
        facts=facts,
        ai_response=ai_response
    )

    assert len(result.insights) == 1


def test_partially_valid_response(facts):

    ai_response = AIInsightsResponse(
        insights=[
            AIInsightSuggestion(
                fact_id="category_0",
                title="Fuel expenses",
                recommendation="Review travel expenses.",
                priority="medium"
            ),
            AIInsightSuggestion(
                fact_id="category_99",
                title="Shopping expenses",
                recommendation="Reduce shopping expenses.",
                priority="high"
            )
        ]
    )

    result = validate_and_build_insights(
        facts=facts,
        ai_response=ai_response
    )

    assert len(result.insights) == 1
    assert result.insights[0].title == "Fuel expenses"
    assert result.insights[0].observation == facts[0]["observation"]
