
from google.genai import types

from app.ai.providers.gemini import (
    generate_content_with_retry,
    GEMINI_MODEL
)

from app.ai.schemas.spending_insights import (
    SpendingInsightsResponse
)

from app.ai.prompts.spending_insights import (
    build_spending_insights_prompt
)


def generate_spending_insights(
    current_month_data: dict,
    previous_month_data: dict,
    spending_changes: dict
) -> SpendingInsightsResponse:

    prompt = build_spending_insights_prompt(
        current_month_data=current_month_data,
        previous_month_data=previous_month_data,
        spending_changes=spending_changes
    )

    response = generate_content_with_retry(
        model=GEMINI_MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=SpendingInsightsResponse,
            temperature=0.2
        )
    )

    if response.parsed is not None:
        return SpendingInsightsResponse.model_validate(
            response.parsed
        )

    if response.text:
        return SpendingInsightsResponse.model_validate_json(
            response.text
        )

    raise ValueError("Gemini returned an empty response")
