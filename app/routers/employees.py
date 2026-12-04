from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.employee import EmployeeCreate, EmployeeResponse, EmployeeUpdate
from app.services import employee_service
from app.core import security


router = APIRouter(
    prefix="/employees",
    tags=["Employees"],
    dependencies=[Depends(security.get_current_admin)]
)


@router.get("", response_model=list[EmployeeResponse])
def get_employees(
    skip: int = 0,
    limit: int = 5,
    department: str | None = None,
    search: str | None = None,
    sort_by: str = "id",
    sort_order: str = "asc",
    db: Session = Depends(get_db)
):
    return employee_service.get_all_employees(
        db, skip, limit, department, search, sort_by, sort_order
    )


@router.get("/{id}", response_model=EmployeeResponse)
def get_employee(id: int, db: Session = Depends(get_db)):
    return employee_service.get_employee_by_id(db,id)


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


@router.put("/{id}", response_model=EmployeeResponse)
def update_employee(
    id: int,
    employee: EmployeeCreate,
    db: Session = Depends(get_db)
):
    return employee_service.update_employee(db, id, employee)


@router.patch("/{id}", response_model=EmployeeResponse)
def patch_employee(
    id: int,
    employee: EmployeeUpdate,
    db: Session = Depends(get_db)
):
    return employee_service.patch_employee(db, id, employee)


@router.delete("/{id}")
def delete_employee(
    id: int,
    db: Session = Depends(get_db)
):
    return employee_service.delete_employee(db, id)