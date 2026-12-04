from fastapi import APIRouter, Depends, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.admin import AdminCreate, AdminResponse, RefreshTokenRequest
from app.services import admin_service


router = APIRouter(
    prefix="/admin",
    tags=["Admin"]
)


@router.post(
    "/register",
    response_model=AdminResponse,
    status_code=status.HTTP_201_CREATED
)
def register_admin(
    admin: AdminCreate,
    db: Session = Depends(get_db)
):
    return admin_service.register_admin(db, admin)


@router.post("/login")
def login_admin(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    return admin_service.login_admin(
        db,
        form_data.username,
        form_data.password
    )

@router.post("/refresh")
def refresh_token(
    request: RefreshTokenRequest,
    db: Session = Depends(get_db)
):
    return admin_service.refresh_access_token(
        db, request.refresh_token
    )