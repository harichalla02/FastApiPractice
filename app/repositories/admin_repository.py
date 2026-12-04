from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from app.models.admin import Admin


def get_admin_by_username(db: Session, username: str):
    return db.query(Admin).filter(
        Admin.username == username
    ).first()


def create_admin(
    db: Session,
    username: str,
    hashed_password: str
):
    new_admin = Admin(
        username=username,
        password=hashed_password
    )

    try:
        db.add(new_admin)
        db.commit()

    except SQLAlchemyError:
        db.rollback()
        raise

    db.refresh(new_admin)

    return new_admin