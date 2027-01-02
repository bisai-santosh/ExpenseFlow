
import pytest
from unittest.mock import patch, MagicMock
from google.genai.errors import APIError

from app.ai.providers.gemini import (
    generate_content_with_retry
)


@patch("app.ai.providers.gemini.time.sleep")
@patch("app.ai.providers.gemini.gemini_client.models.generate_content")
def test_retry_on_temporary_failure(mock_generate, mock_sleep):

    mock_response = MagicMock()

    error = APIError(
        503,
        {"error": {
            "code": 503,
            "message": "Service unavailable",
            "status": "UNAVAILABLE"
        }}
    )

    mock_generate.side_effect = [
        error,
        mock_response
    ]

    result = generate_content_with_retry(
        model="test-model",
        contents="Test prompt",
        config=None
    )

    assert result is mock_response
    assert mock_generate.call_count == 2
    mock_sleep.assert_called_once()


@patch("app.ai.providers.gemini.time.sleep")
@patch("app.ai.providers.gemini.gemini_client.models.generate_content")
def test_no_retry_on_permanent_failure(mock_generate, mock_sleep):

    mock_generate.side_effect = APIError(
        400,
        {"error": {
            "code": 400,
            "message": "Invalid request",
            "status": "INVALID_ARGUMENT"
        }}
    )

    with pytest.raises(APIError):
        generate_content_with_retry(
            model="test-model",
            contents="Test prompt",
            config=None
        )

    mock_generate.assert_called_once()
    mock_sleep.assert_not_called()
