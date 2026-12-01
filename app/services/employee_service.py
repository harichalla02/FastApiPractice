from app.schemas.employee import EmployeeCreate
from sqlalchemy.orm import Session
from app.models.employee import Employee



def get_all_employees(db: Session, skip: int, limit: int, department: str | None = None):
    
    query = db.query(Employee)

    if department:
        query = query.filter(Employee.department == department)

    return query.order_by(Employee.id).offset(skip).limit(limit).all()

def get_employee_by_id(id: int, db: Session):
    return db.query(Employee).filter(Employee.id == id).first()


def create_employee(employee: EmployeeCreate, db: Session):
    new_employee = Employee(**employee.model_dump())

    db.add(new_employee)
    db.commit()
    db.refresh(new_employee)

    return new_employee