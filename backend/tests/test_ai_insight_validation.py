
from unittest.mock import patch, MagicMock

from app.ai.services.spending_insights import (
    generate_spending_insights
)

from app.ai.schemas.spending_insights import (
    AIInsightsResponse
)


def test_generate_spending_insights():

    facts = [
        {
            "fact_id": "category_0",
            "observation": "Fuel spending increased by 91.75%."
        }
    ]

    mock_response = MagicMock()

    mock_response.parsed = None

    mock_response.text = """
    {
        "insights": [
            {
                "fact_id": "category_0",
                "title": "Rising fuel expenses",
                "recommendation": "Review travel expenses.",
                "priority": "medium"
            }
        ]
    }
    """

    with patch(
        "app.ai.services.spending_insights.generate_content_with_retry"
    ) as mock_generate:

        mock_generate.return_value = mock_response

        result = generate_spending_insights(facts)

        assert isinstance(result, AIInsightsResponse)

        assert len(result.insights) == 1

        assert result.insights[0].fact_id == "category_0"

        mock_generate.assert_called_once()
