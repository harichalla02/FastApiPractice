from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from app.models.admin import Admin
from sqlalchemy import select


def get_admin_by_username(db: Session, username: str):
    stmt = select(Admin).where(Admin.username == username)

    return db.execute(stmt).scalars().first()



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