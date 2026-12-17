from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.repositories import category_repository

from app.services.insights_cache_service import (
    invalidate_spending_insights
)

def create_category(db: Session, name: str, current_user):
    # Remove extra spaces and normalize whitespace
    name = " ".join(name.split())

    if not name:
        raise HTTPException(
            status_code=422,
            detail="Category name cannot be empty"
        )

    categories = category_repository.get_user_categories(
        db, current_user.id
    )

    # Prevent duplicate names, ignoring uppercase/lowercase differences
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

def update_category(db: Session, category_id: int, name: str, current_user):
    name = " ".join(name.split())

    if not name:
        raise HTTPException(status_code=422, detail="Category name cannot be empty")

    category = category_repository.get_category_by_id(
        db, category_id, current_user.id
    )

    if not category:
        raise HTTPException(status_code=404, detail="Category not found")

    categories = category_repository.get_user_categories(db, current_user.id)

    if any(
        c.id != category_id and c.name.casefold() == name.casefold()
        for c in categories
    ):
        raise HTTPException(status_code=409, detail="Category already exists")

    updated_category = category_repository.update_category(
        db,
        category,
        name
    )

    invalidate_spending_insights(current_user.id)

    return updated_category

def delete_category(db: Session, category_id: int, current_user):
    category = category_repository.get_category_by_id(
        db, category_id, current_user.id
    )

    if not category:
        raise HTTPException(status_code=404, detail="Category not found")

    category_repository.delete_category(db, category)

    invalidate_spending_insights(current_user.id)