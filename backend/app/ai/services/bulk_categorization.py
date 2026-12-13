from google.genai import types

from app.ai.schemas.bulk_categorization import BulkCategorySuggestion
from app.ai.prompts.bulk_categorization import (
    build_bulk_categorization_prompt
)

from app.ai.providers.gemini import (
    generate_content_with_retry,
    GEMINI_MODEL
)

def suggest_categories(
    descriptions: list[str],
    existing_categories: list[str]
) -> dict[int, object]:

    if not descriptions:
        return {}

    prompt = build_bulk_categorization_prompt(
        descriptions,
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
        result = BulkCategorySuggestion.model_validate(response.parsed)
    elif response.text:
        result = BulkCategorySuggestion.model_validate_json(response.text)
    else:
        raise ValueError("Gemini returned an empty response")

    # Validate the returned expense indexes.
    suggestions = {}

    for item in result.suggestions:
        if item.expense_index >= len(descriptions):
            continue

        # Duplicate indexes are ambiguous, so don't use either result.
        if item.expense_index in suggestions:
            suggestions[item.expense_index] = None
        else:
            suggestions[item.expense_index] = item

    return suggestions