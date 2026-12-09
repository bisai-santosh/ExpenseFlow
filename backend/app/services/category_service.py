
from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.repositories import category_repository


def create_category(db: Session, name: str, current_user):
    # Normalize whitespace
    name = " ".join(name.split())


    categories = category_repository.get_user_categories(
        db, current_user.id
    )

    if any(c.name.casefold() == name.casefold() for c in categories):
        raise HTTPException(
            status_code=409,
            detail="Category already exists"
        )

    return category_repository.create_category(
        db, current_user.id, name
    )


def get_user_categories(db: Session, current_user):
    return category_repository.get_user_categories(
        db, current_user.id
    )
