
from app.ai.services.evaluation import (
    evaluate_recommendation
)


result = evaluate_recommendation(
    fact="Fuel spending increased by 91.75%.",
    recommendation="Review travel frequency and combine trips.",
    expected_behaviour="Suggest reviewing fuel expenses without assuming income."
)

print(result.model_dump_json(indent=2))

average_score = (
    result.relevance
    + result.groundedness
    + result.actionability
    + result.clarity
) / 4

print(f"Average score: {average_score}/5")
