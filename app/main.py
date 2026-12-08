from fastapi import FastAPI
from app.routers import departments, employees_v2, employees
from app.routers import admin as admin_router
from app.services import employee_service
from app.models import admin as admin_model, employee
from app.database import engine
from app.models.base import Base


Base.metadata.create_all(bind= engine)

app = FastAPI()

app.include_router(employees.router, prefix="/api/v1")
app.include_router(departments.router, prefix="/api/v1")
app.include_router(employees_v2.router, prefix="/api/v2")
app.include_router(admin_router.router, prefix="/api/v1")

