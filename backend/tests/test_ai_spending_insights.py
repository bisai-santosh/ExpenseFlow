import pytest
from pydantic import ValidationError
from unittest.mock import MagicMock, patch
from app.ai.services.spending_insights import (
    generate_spending_insights
)


def test_invalid_json_response():

    mock_response = MagicMock()
    mock_response.parsed = None
    mock_response.text = "Some random invalid JSON"

    with patch(
        "app.ai.services.spending_insights.generate_content_with_retry"
    ) as mock_generate:

        mock_generate.return_value = mock_response

        with pytest.raises(ValidationError):
            generate_spending_insights([])


def test_empty_ai_response():

    mock_response = MagicMock()
    mock_response.parsed = None
    mock_response.text = None

    with patch(
        "app.ai.services.spending_insights.generate_content_with_retry"
    ) as mock_generate:

        mock_generate.return_value = mock_response

        with pytest.raises(
            ValueError,
            match="Empty AI response"
        ):
            generate_spending_insights([])


def test_ai_service_failure():

    with patch(
        "app.ai.services.spending_insights.generate_content_with_retry"
    ) as mock_generate:

        mock_generate.side_effect = RuntimeError(
            "AI service unavailable"
        )

        with pytest.raises(
            RuntimeError,
            match="AI service unavailable"
        ):
            generate_spending_insights([])


def test_ai_timeout():

    with patch(
        "app.ai.services.spending_insights.generate_content_with_retry"
    ) as mock_generate:

        mock_generate.side_effect = TimeoutError(
            "AI request timed out"
        )

        with pytest.raises(TimeoutError):
            generate_spending_insights([])
