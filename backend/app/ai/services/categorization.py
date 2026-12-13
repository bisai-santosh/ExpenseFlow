from google.genai import types

from app.ai.providers.gemini import gemini_client, GEMINI_MODEL
from app.ai.schemas.categorization import CategorySuggestion
from app.ai.prompts.categorization import build_categorization_prompt


def suggest_category(
    description: str,
    existing_categories: list[str]
) -> CategorySuggestion:

    prompt = build_categorization_prompt(
        description,
        existing_categories
    )

    response = generate_content_with_retry(
        model=GEMINI_MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=BulkCategorySuggestion,
            temperature=0.1
        )
    )

    if response.parsed is not None:
        return CategorySuggestion.model_validate(response.parsed)

    if response.text:
        return CategorySuggestion.model_validate_json(response.text)

    raise ValueError("Gemini returned an empty response")