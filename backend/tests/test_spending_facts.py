
from app.ai.services.spending_facts import (
    generate_spending_facts
)

spending_changes = {
    "current_total": 24000,
    "previous_total": 20000,
    "category_changes": [
        {
            "category": "Fuel",
            "current_spending": 2301,
            "previous_spending": 1200
        },
        {
            "category": "Food",
            "current_spending": 450,
            "previous_spending": 7650
        },
        {
            "category": "Investments",
            "current_spending": 2500,
            "previous_spending": 0
        }
    ]
}

facts = generate_spending_facts(spending_changes)

for fact in facts:
    print(fact)
