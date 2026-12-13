from sqlalchemy.orm import Session

from app.ai.services.categorization import suggest_category
from app.repositories import category_repository


CONFIDENCE_THRESHOLD = 0.75


def categorize_expense(
    db: Session,
    user_id: int,
    description: str
) -> int | None:

    categories = category_repository.get_user_categories(
        db, user_id
    )

    existing_names = [category.name for category in categories]

    try:
        suggestion = suggest_category(
            description=description,
            existing_categories=existing_names
        )
    except Exception as exc:
        print(f"AI categorisation failed: {exc}")
        return None

        if (
            not suggestion.category
            or suggestion.confidence < CONFIDENCE_THRESHOLD
        ):
            return None

        suggested_name = " ".join(suggestion.category.split())

        for category in categories:
            if category.name.casefold() == suggested_name.casefold():
                return category.id

        new_category = category_repository.create_category_pending(
            db=db,
            user_id=user_id,
            name=suggested_name
        )

        return new_category.id

  