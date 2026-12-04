from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException, status

from app.repositories import admin_repository
from app.schemas.admin import AdminCreate
from app.core import security


def register_admin(db: Session, admin: AdminCreate):

    existing_admin = admin_repository.get_admin_by_username(
        db, admin.username
    )

    if existing_admin:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Username already exists"
        )

    hashed_password = security.hashed_password(admin.password)

    try:
        return admin_repository.create_admin(
            db, admin.username, hashed_password
        )
    except IntegrityError as exc:
        if exc.orig.args and exc.orig.args[0] == 1062:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Username already exists"
            )
        raise


def login_admin(db: Session, username: str, password: str):

    admin = admin_repository.get_admin_by_username(
        db, username
    )

    if not admin or not security.verify_password(
        password, admin.password
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password",
            headers={"WWW-Authenticate": "Bearer"}
        )

    access_token = security.create_access_token(
        data={"sub": admin.username}
    )

    refresh_token = security.create_refresh_token(
    data={"sub": admin.username}
)
    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer"
    }

def refresh_access_token(db: Session, refresh_token: str):

    username = security.verify_refresh_token(refresh_token)

    admin = admin_repository.get_admin_by_username(
        db, username
    )

    if admin is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Admin not found"
        )

    access_token = security.create_access_token(
        data={"sub": admin.username}
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }