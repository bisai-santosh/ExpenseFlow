from sqlalchemy.orm import Session

from app.ai.services.bulk_categorization import suggest_categories
from app.repositories import category_repository


CONFIDENCE_THRESHOLD = 0.75


def categorize_expenses(
    db: Session,
    user_id: int,
    descriptions: list[str]
) -> list[int | None]:

    categories = category_repository.get_user_categories(
        db, user_id
    )

    # Keep a lookup of this customer's existing categories.
    category_lookup = {
        category.name.casefold(): category
        for category in categories
    }

    try:
        suggestions = suggest_categories(
            descriptions=descriptions,
            existing_categories=list(category_lookup.keys())
        )
    except Exception as exc:
        print(f"Bulk AI categorisation failed: {exc}")
        return [None] * len(descriptions)

    category_ids = []

    for index in range(len(descriptions)):
        suggestion = suggestions.get(index)

        if (
            suggestion is None
            or suggestion.category is None
            or suggestion.confidence < CONFIDENCE_THRESHOLD
        ):
            category_ids.append(None)
            continue

        name = " ".join(suggestion.category.split())
        normalized_name = name.casefold()

        if not name:
            category_ids.append(None)
            continue

        # Reuse existing or newly created category.
        category = category_lookup.get(normalized_name)

        if category is None:
            category = category_repository.create_category_pending(
                db=db,
                user_id=user_id,
                name=name
            )
            category_lookup[normalized_name] = category

        category_ids.append(category.id)

    return category_ids