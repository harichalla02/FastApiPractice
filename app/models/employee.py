from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column
from .base import Base

class Employee(Base):
    __tablename__ = "employees"
    id:Mapped[int] = mapped_column(primary_key=True, index=True)
    name:Mapped[str] = mapped_column(String(100))
    email:Mapped[str] = mapped_column(String(150), unique=True, index=True)
    department:Mapped[str] = mapped_column(String(100))
    salary:Mapped[float] = mapped_column()