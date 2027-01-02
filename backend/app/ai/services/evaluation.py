
from google.genai import types

from app.ai.providers.gemini import (
    GEMINI_MODEL,
    generate_content_with_retry
)

from app.ai.schemas.evaluation import EvaluationScore
from app.ai.prompts.evaluation import build_evaluation_prompt


def evaluate_recommendation(
    fact: str,
    recommendation: str,
    expected_behaviour: str
) -> EvaluationScore:

    prompt = build_evaluation_prompt(
        fact,
        recommendation,
        expected_behaviour
    )

    response = generate_content_with_retry(
        model=GEMINI_MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=EvaluationScore,
            temperature=0.0
        )
    )

    if response.parsed is not None:
        return EvaluationScore.model_validate(
            response.parsed
        )

    if not response.text:
        raise ValueError("Empty evaluation response")

    return EvaluationScore.model_validate_json(
        response.text
    )
