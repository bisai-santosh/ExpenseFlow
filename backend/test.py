from app.ai.services.categorization import suggest_category

existing_categories = [
    "Food",
    "Transportation",
    "Entertainment",
    "Shopping"
]

result = suggest_category(
    description="Petrol for my bike",
    existing_categories=existing_categories
)

print(result)
print("Suggested category:", result.category)
print("Confidence:", result.confidence)
print("Reason:", result.reason)