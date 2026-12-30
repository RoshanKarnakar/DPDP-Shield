
from sqlalchemy.orm import Session

from app.core.security import hash_password, verify_password
from app.models import User
from app.repositories.user_repository import (
    create_user,
    get_user_by_email,
)


def register_user(db: Session, email: str, password: str) -> User:
    existing_user = get_user_by_email(db, email)

    if existing_user:
        raise ValueError("Email is already registered")

    hashed_password = hash_password(password)

    return create_user(
        db=db,
        email=email,
        password_hash=hashed_password,
    )


def authenticate_user(
    db: Session,
    email: str,
    password: str,
) -> User | None:

    user = get_user_by_email(db, email.lower())

    if user is None:
        return None

    if not user.is_active:
        return None

    if not verify_password(password, user.password_hash):
        return None

    return user
