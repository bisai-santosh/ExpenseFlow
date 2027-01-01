
from app.ai.services.spending_insights import (
    generate_spending_insights
)

facts = [
    {
        "fact_id": "category_0",
        "observation": "Fuel spending increased by 91.75%."
    },
    {
        "fact_id": "category_1",
        "observation": "Uncategorised expenses account for 43% of spending."
    }
]

result = generate_spending_insights(facts)

print(result.model_dump_json(indent=2))
