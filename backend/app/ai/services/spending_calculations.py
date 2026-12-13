
def calculate_spending_changes(
    current_data: dict,
    previous_data: dict
) -> dict:

    current_total = float(current_data["total_spending"])
    previous_total = float(previous_data["total_spending"])

    if previous_total == 0:
        total_change_percentage = None
    else:
        total_change_percentage = round(
            ((current_total - previous_total) / previous_total) * 100,
            2
        )

    current_categories = {
        item["category"]: float(item["total"])
        for item in current_data["category_breakdown"]
    }

    previous_categories = {
        item["category"]: float(item["total"])
        for item in previous_data["category_breakdown"]
    }

    category_changes = []

    all_categories = (
        set(current_categories) | set(previous_categories)
    )

    for category in all_categories:
        current = current_categories.get(category, 0)
        previous = previous_categories.get(category, 0)

        if previous == 0:
            change_percentage = None
        else:
            change_percentage = round(
                ((current - previous) / previous) * 100,
                2
            )

        category_changes.append({
            "category": category,
            "current_spending": current,
            "previous_spending": previous,
            "change_percentage": change_percentage
        })

    return {
        "current_total": current_total,
        "previous_total": previous_total,
        "total_change_percentage": total_change_percentage,
        "category_changes": category_changes
    }
