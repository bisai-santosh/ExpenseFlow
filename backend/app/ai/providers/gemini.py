from google import genai
from google.genai import types

from app.core.config import settings
import time
import random
from google.genai.errors import APIError

gemini_client = genai.Client(
    api_key=settings.GEMINI_API_KEY,
    http_options=types.HttpOptions(
        timeout=30000,
        retry_options=types.HttpRetryOptions(
            attempts=1
        )
    )
)

GEMINI_MODEL = "gemini-3.1-flash-lite"

RETRYABLE_STATUS_CODES = {429, 500, 502, 503, 504}

def generate_content_with_retry(*, model, contents, config):
    max_attempts = 2

    for attempt in range(max_attempts):
        try:
            return gemini_client.models.generate_content(
                model=model,
                contents=contents,
                config=config
            )

        except APIError as exc:
            status_code = getattr(exc, "code", None)

            if status_code not in RETRYABLE_STATUS_CODES:
                raise

            if attempt == max_attempts - 1:
                raise

            delay = (2 ** attempt) + random.uniform(0, 0.5)
            print(
                f"Gemini temporary error ({status_code}). "
                f"Retrying in {delay:.1f} seconds..."
            )
            time.sleep(delay)
