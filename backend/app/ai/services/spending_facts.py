
from decimal import Decimal


def generate_spending_facts(spending_changes: dict) -> list[dict]:

    facts = []

    current_total = Decimal(
        str(spending_changes["current_total"])
    )

    previous_total = Decimal(
        str(spending_changes["previous_total"])
    )

    # Total spending fact
    facts.append({
        "fact_id": "total_spending",
        "observation": (
            f"Current month recorded spending is "
            f"INR {current_total:,.2f}, compared to "
            f"INR {previous_total:,.2f} last month."
        )
    })

    # Category-level facts
    for index, item in enumerate(
        spending_changes["category_changes"]
    ):
        category = item["category"]

        current = Decimal(str(item["current_spending"]))
        previous = Decimal(str(item["previous_spending"]))

        if current == previous:
            continue

        if previous == 0:
            observation = (
                f"{category} has recorded spending of "
                f"INR {current:,.2f} this month, with "
                f"no recorded spending last month."
            )

        else:
            percentage = (
                (current - previous) / previous
            ) * 100

            direction = (
                "increased" if current > previous
                else "decreased"
            )

            observation = (
                f"Recorded {category} spending {direction} "
                f"by {abs(percentage):.2f}%, from "
                f"INR {previous:,.2f} to INR {current:,.2f}."
            )

        facts.append({
            "fact_id": f"category_{index}",
            "observation": observation
        })

        # Highlight uncategorised spending
        if (
            category.casefold() == "uncategorised"
            and current_total > 0
            and current > 0
        ):
            share = (current / current_total) * 100

            facts.append({
                "fact_id": "uncategorised_share",
                "observation": (
                    f"Uncategorised expenses account for "
                    f"{share:.2f}% of current month spending."
                )
            })

    return facts
