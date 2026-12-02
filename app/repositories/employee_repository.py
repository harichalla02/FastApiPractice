from sqlalchemy.orm import Session
from app.models.employee import Employee
from sqlalchemy.exc import IntegrityError
from sqlalchemy.exc import SQLAlchemyError


def get_all_employees(
    db: Session,
    skip: int,
    limit: int,
    department: str = None,
    search: str = None,
    sort_by: str = "id",
    sort_order: str = "asc"
):
    query = db.query(Employee)

    if department:
        query = query.filter(Employee.department == department)

    if search:
        query = query.filter(Employee.name.ilike(f"%{search}%"))

    sort_columns = {
        "id": Employee.id,
        "name": Employee.name,
        "salary": Employee.salary,
        "department": Employee.department
    }

    column = sort_columns.get(sort_by, Employee.id)

    if sort_order == "desc":
        query = query.order_by(column.desc())
    else:
        query = query.order_by(column.asc())

    return query.order_by(Employee.id.asc()).offset(skip).limit(limit).all()


def get_employee_by_id(db: Session, id: int):
    return db.query(Employee).filter(
        Employee.id == id
    ).first()

def get_employee_by_email(db: Session, email: str):
    return db.query(Employee).filter(
        Employee.email == email
    ).first()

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