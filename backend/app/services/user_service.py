from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.repositories import user_repository
from app.core.security import password_hash, verify_password
from app.core.jwt import create_access_token



def register_user(db: Session, user_data: dict):

    existing_user = user_repository.get_user_by_email(
        db, user_data["email"]
    )

    if existing_user:
        raise HTTPException(
            status_code=409,
            detail="Email already registered"
        )

    user_data["password_hash"] = password_hash(
        user_data.pop("password")
    )

    try:
        return user_repository.create_user(db, user_data)

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Email already registered"
        )

def login_user(db, email: str, password: str):

    user = user_repository.get_user_by_email(db, email)

    if not user or not verify_password(
        password,
        user.password_hash
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
            headers={"WWW-Authenticate": "Bearer"}
        )

    token = create_access_token(user.id)

    return {
        "access_token": token,
        "token_type": "bearer"
    }