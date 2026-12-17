
from google.genai import types

from app.ai.providers.gemini import (
    GEMINI_MODEL,
    generate_content_with_retry
)

from app.ai.prompts.spending_insights import (
    build_spending_insights_prompt
)

from app.ai.schemas.spending_insights import (
    AIInsightsResponse
)


def generate_spending_insights(
    facts: list[dict]
) -> AIInsightsResponse:

    prompt = build_spending_insights_prompt(facts)

    response = generate_content_with_retry(
        model=GEMINI_MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=AIInsightsResponse,
            temperature=0.2
        )
    )

    if response.parsed is not None:
        return AIInsightsResponse.model_validate(
            response.parsed
        )

    if not response.text:
        raise ValueError("Empty AI response")

    return AIInsightsResponse.model_validate_json(
        response.text
    )
