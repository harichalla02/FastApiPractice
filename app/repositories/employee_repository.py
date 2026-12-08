from sqlalchemy.orm import Session
from app.models.employee import Employee
from app.models.admin import Admin
from sqlalchemy.exc import IntegrityError
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy import select

def get_all_employees(
    db: Session,
    skip: int,
    limit: int,
    department: str | None = None,
    search: str | None = None,
    sort_by: str = "id",
    sort_order: str = "asc"
):
    stmt = select(Employee)

    if department:
        stmt = stmt.where(Employee.department == department)

    if search:
        stmt = stmt.where(Employee.name.ilike(f"%{search}%"))

    sort_columns = {
        "id": Employee.id,
        "name": Employee.name,
        "salary": Employee.salary,
        "department": Employee.department
    }

    column = sort_columns.get(sort_by, Employee.id)

    if sort_order == "desc":
        stmt = stmt.order_by(column.desc())
    else:
        stmt = stmt.order_by(column.asc())

    stmt = stmt.order_by(Employee.id.asc()).offset(skip).limit(limit)

    return db.scalars(stmt).all()


def get_employee_by_id(db: Session, id: int):
    stmt = select(Employee).where(Employee.id == id)

    return db.execute(stmt).scalars().first()

def get_employee_by_email(db: Session, email: str):
    stmt = select(Employee).where(Employee.email == email)

    return db.execute(stmt).scalars().first()


def create_employee(db: Session, employee_data: dict):
    new_employee = Employee(**employee_data)
    try:
        db.add(new_employee)
        db.commit()
    except SQLAlchemyError:
        db.rollback()
        raise
    db.refresh(new_employee)

    return new_employee

def update_employee(
    db: Session,
    db_employee: Employee,
    update_data: dict
):
    try:
        for key, value in update_data.items():
            setattr(db_employee, key, value)
        db.commit()

    except SQLAlchemyError:
        db.rollback()
        raise

    db.refresh(db_employee)

    return db_employee

def delete_employee(db: Session, db_employee: Employee):
    try:
        db.delete(db_employee)
        db.commit()
    except SQLAlchemyError:
        db.rollback()
        raise