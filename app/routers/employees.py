from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.employee import EmployeeCreate, EmployeeResponse
from app.services import employee_service


router = APIRouter(
    prefix="/employees",
    tags=["Employees"]
)


@router.get("", response_model=list[EmployeeResponse])
def get_employees(
    skip: int = 0,
    limit: int = 5,
    department: str | None = None,
    db: Session = Depends(get_db)
):
    return employee_service.get_all_employees(
        db, skip, limit, department
    )


@router.get("/{id}", response_model=EmployeeResponse)
def get_employee(id: int, db: Session = Depends(get_db)):

    employee = employee_service.get_employee_by_id(id, db)

    if employee is None:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    return employee


@router.post(
    "",
    response_model=EmployeeResponse,
    status_code=status.HTTP_201_CREATED
)
def create_employee(
    employee: EmployeeCreate,
    db: Session = Depends(get_db)
):
    return employee_service.create_employee(employee, db)