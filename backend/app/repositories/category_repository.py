
from sqlalchemy.orm import Session
from app.models.category import Category


def create_category(db: Session, user_id: int, name: str):
    category = Category(user_id=user_id, name=name)

    db.add(category)
    db.commit()
    db.refresh(category)

    return category


def get_user_categories(db: Session, user_id: int):
    return (
        db.query(Category)
        .filter(Category.user_id == user_id)
        .order_by(Category.name.asc())
        .all()
    )


def get_category_by_id(db: Session, category_id: int, user_id: int):
    return (
        db.query(Category)
        .filter(
            Category.id == category_id,
            Category.user_id == user_id
        )
        .first()
    )

def update_category(db: Session, category, name: str):
    category.name = name
    db.commit()
    db.refresh(category)
    return category


def delete_category(db: Session, category):
    db.delete(category)
    db.commit()

def create_category_pending(db: Session, user_id: int, name: str):
    category = Category(user_id=user_id, name=name)
    db.add(category)
    db.flush()
    return category