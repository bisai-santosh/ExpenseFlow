
import json
from pathlib import Path

from datetime import datetime, timezone
from app.ai.providers.gemini import GEMINI_MODEL


from app.ai.services.spending_insights import (
    generate_spending_insights
)

from app.ai.services.evaluation import (
    evaluate_recommendation
)

from app.ai.services.insight_validation import (
    validate_and_build_insights
)

PROMPT_VERSION = "v2"

BASE_DIR = Path(__file__).resolve().parent

dataset_path = BASE_DIR / "spending_insights_dataset.json"

with dataset_path.open(encoding="utf-8") as file:
    dataset = json.load(file)


results = []

for item in dataset:

    print(f"Evaluating {item['id']}...")

    facts = [
        {
            "fact_id": item["id"],
            "observation": item["fact"]
        }
    ]

    try:
        # Generate recommendation
        ai_response = generate_spending_insights(facts)

        validated = validate_and_build_insights(
            facts=facts,
            ai_response=ai_response
        )

        recommendation = (
            validated.insights[0].recommendation
        )

        # Evaluate recommendation
        scores = evaluate_recommendation(
            fact=item["fact"],
            recommendation=recommendation,
            expected_behaviour=item["expected_behaviour"]
        )

        average = (
            scores.relevance
            + scores.groundedness
            + scores.actionability
            + scores.clarity
        ) / 4

        passed = (
            scores.relevance >= 4
            and scores.groundedness >= 4
            and scores.actionability >= 3
            and scores.clarity >= 3
            and average >= 4
        )

        results.append({
            "id": item["id"],
            "fact": item["fact"],
            "recommendation": recommendation,
            "scores": scores.model_dump(),
            "average": average,
            "status": "PASS" if passed else "FAIL"
        })

    except Exception as exc:

        results.append({
            "id": item["id"],
            "status": "ERROR",
            "error": str(exc)
        })

reports_dir = BASE_DIR / "reports"
reports_dir.mkdir(exist_ok=True)

timestamp = datetime.now(timezone.utc).strftime(
    "%Y%m%d_%H%M%S_%f"
)

report_path = reports_dir / (
    f"evaluation_{PROMPT_VERSION}_{timestamp}.json"
)

report = {
    "prompt_version": PROMPT_VERSION,
    "model": GEMINI_MODEL,
    "timestamp": timestamp,
    "results": results
}

with report_path.open("w", encoding="utf-8") as file:
    json.dump(report, file, indent=2, ensure_ascii=False)

print(f"Report saved to: {report_path}")


# 3. Generate an evaluation summary

total = len(results)

passed = sum(
    item["status"] == "PASS"
    for item in results
)

failed = sum(
    item["status"] == "FAIL"
    for item in results
)

errors = sum(
    item["status"] == "ERROR"
    for item in results
)

scored_results = [
    item["average"]
    for item in results
    if "average" in item
]

overall_average = (
    sum(scored_results) / len(scored_results)
    if scored_results else 0
)

pass_rate = (passed / total * 100) if total else 0

print("\nEvaluation Summary")
print("------------------")
print(f"Total cases: {total}")
print(f"Passed: {passed}")
print(f"Failed: {failed}")
print(f"Errors: {errors}")
print(f"Average score: {overall_average:.2f}/5")
print(f"Pass rate: {pass_rate:.2f}%")
