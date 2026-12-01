from fastapi import FastAPI
from app.routers import departments, employees_v2
from app.routers import employees
from app.services import employee_service
from app.models import employee
from app.database import engine

employee.Base.metadata.create_all(bind= engine)

app = FastAPI()

app.include_router(employees.router, prefix="/api/v1")
app.include_router(departments.router, prefix="/api/v1")
app.include_router(employees_v2.router, prefix="/api/v2")
