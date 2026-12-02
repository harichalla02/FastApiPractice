from app.schemas.employee import EmployeeCreate, EmployeeUpdate
from sqlalchemy.orm import Session
from app.models.employee import Employee
from app.repositories import employee_repository
from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
import logging

logger = logging.getLogger(__name__)


def get_all_employees(
    db: Session,
    skip: int,
    limit: int,
    department: str = None,
    search: str = None,
    sort_by: str = "id",
    sort_order: str = "asc"
):
    return employee_repository.get_all_employees(
        db, skip, limit, department, search,
        sort_by, sort_order
    )


def get_employee_by_id(id: int, db: Session):
    employee = employee_repository.get_employee_by_id(id,db)
    if employee is None:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
            )
    return employee

def create_employee(employee: EmployeeCreate, db: Session):
    existing_employee = employee_repository.get_employee_by_email(
        db, employee.email
    )

    if existing_employee:
        raise HTTPException(
            status_code=409,
            detail="Email already exists"
        )

    if employee.salary <= 0:
        raise HTTPException(
            status_code=400,
            detail="Salary must be greater than zero"
        )
    try:
        return employee_repository.create_employee(
            db, employee.model_dump()
        )
    except IntegrityError as e:
        if e.orig.args and e.orig.args[0] == 1062:
            raise HTTPException(
                status_code=409,
                detail="Duplicate employee data"
            )

        logger.exception("Employee integrity error")
        raise HTTPException(
            status_code=500,
            detail="Database integrity error"
        )

    except SQLAlchemyError:
        logger.exception("Employee creation failed")
        raise HTTPException(
            status_code=500,
            detail="Database operation failed"
        )

def update_employee(db: Session, id: int, employee: EmployeeCreate):

    db_employee = get_employee_by_id(db, id)

    existing_employee = employee_repository.get_employee_by_email(
        db, employee.email
    )

    if existing_employee and existing_employee.id != id:
        raise HTTPException(
            status_code=409,
            detail="Email already exists"
        )

    if employee.salary <= 0:
        raise HTTPException(
            status_code=400,
            detail="Salary must be greater than zero"
        )
    try:
        return employee_repository.update_employee(
            db, db_employee, employee.model_dump()
        )
    except IntegrityError as e:

        if e.orig.args and e.orig.args[0] == 1062:
            raise HTTPException(
                status_code=409,
                detail="Duplicate employee data"
            )

        logger.exception("Employee integrity error")

        raise HTTPException(
            status_code=500,
            detail="Database integrity error"
        )

    except SQLAlchemyError:

        logger.exception("Employee creation failed")

        raise HTTPException(
            status_code=500,
            detail="Database operation failed"
        )

def patch_employee(db: Session, id: int, employee: EmployeeUpdate):

    db_employee = get_employee_by_id(db, id)

    update_data = employee.model_dump(exclude_unset=True)

    if any(value is None for value in update_data.values()):
        raise HTTPException(
            status_code=400,
            detail="Employee fields cannot be null"
        )

    if "email" in update_data:
        existing_employee = employee_repository.get_employee_by_email(
            db, update_data["email"]
        )

        if existing_employee and existing_employee.id != id:
            raise HTTPException(
                status_code=409,
                detail="Email already exists"
            )

    if "salary" in update_data and update_data["salary"] <= 0:
        raise HTTPException(
            status_code=400,
            detail="Salary must be greater than zero"
        )
    try:
        return employee_repository.update_employee(
            db, db_employee, update_data
        )
    except IntegrityError as e:

        if e.orig.args and e.orig.args[0] == 1062:
            raise HTTPException(
                status_code=409,
                detail="Duplicate employee data"
            )

        logger.exception("Employee integrity error")

        raise HTTPException(
            status_code=500,
            detail="Database integrity error"
        )

    except SQLAlchemyError:

        logger.exception("Employee creation failed")

        raise HTTPException(
            status_code=500,
            detail="Database operation failed"
        )

def delete_employee(db: Session, id: int):
    db_employee = get_employee_by_id(db, id)

    try:
        employee_repository.delete_employee(db, db_employee)

    except SQLAlchemyError:

        logger.exception("Employee deletion failed")

        raise HTTPException(
            status_code=500,
            detail="Unable to delete employee"
        )
    return {"message": "Employee deleted successfully"}