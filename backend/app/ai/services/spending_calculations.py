
from decimal import Decimal, ROUND_HALF_UP


ZERO = Decimal("0.00")


def calculate_percentage_change(current, previous):

    if previous == ZERO:
        return None

    return (
        (current - previous) / previous * 100
    ).quantize(
        Decimal("0.01"),
        rounding=ROUND_HALF_UP
    )


def calculate_spending_changes(
    current_data,
    previous_data
):

    current_total = Decimal(str(
        current_data["total_spending"]
    ))

    previous_total = Decimal(str(
        previous_data["total_spending"]
    ))

    current_categories = {
        item["category"]: Decimal(str(item["total"]))
        for item in current_data["category_breakdown"]
    }

    previous_categories = {
        item["category"]: Decimal(str(item["total"]))
        for item in previous_data["category_breakdown"]
    }

    category_changes = []

    categories = sorted(
        set(current_categories) | set(previous_categories)
    )

    for category in categories:

        current = current_categories.get(category, ZERO)
        previous = previous_categories.get(category, ZERO)

        category_changes.append({
            "category": category,
            "current_spending": current,
            "previous_spending": previous,
            "change_percentage": calculate_percentage_change(
                current, previous
            )
        })

    return {
        "current_total": current_total,
        "previous_total": previous_total,
        "total_change_percentage": calculate_percentage_change(
            current_total, previous_total
        ),
        "category_changes": category_changes
    }
