from sqlalchemy import select
from pwdlib import PasswordHash
from app.core.config import SECRET_KEY, ALGORITHM, ACCESS_TOKEN_EXPIRE_MINUTES, ACCESS_TOKEN_EXPIRE_DAYS
from datetime import datetime, timezone, timedelta
import jwt
from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends, HTTPException, status
from app import database
from sqlalchemy.orm import Session
from app.models.admin import Admin

password_hash = PasswordHash.recommended()
def hashed_password(password:str):
    return password_hash.hash(password)

def verify_password(plainpassword:str, hashpassword:str):
    return password_hash.verify(plainpassword, hashpassword)

def create_access_token(data:dict):
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes = ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp":expire,
                     "type" : "access"})
    encoded_jwt = jwt.encode(to_encode,SECRET_KEY, ALGORITHM )
    return encoded_jwt

def create_refresh_token(data:dict):
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(days = ACCESS_TOKEN_EXPIRE_DAYS)
    to_encode.update({"exp" : expire,
                     "type" : "refresh"})
    encoded_jwt = jwt.encode(to_encode,SECRET_KEY, ALGORITHM )
    return encoded_jwt

def verify_refresh_token(token: str):
    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM],
            options={"require": ["exp", "sub", "type"]}
        )

        if payload.get("type") != "refresh":
            raise HTTPException(
                status_code=401,
                detail="Invalid token type"
            )

        username = payload.get("sub")

        if not username:
            raise HTTPException(
                status_code=401,
                detail="Invalid refresh token"
            )

        return username

    except jwt.ExpiredSignatureError:
        raise HTTPException(
            status_code=401,
            detail="Refresh token expired"
        )

    except jwt.InvalidTokenError:
        raise HTTPException(
            status_code=401,
            detail="Invalid refresh token"
        )

oauth2_scheme = OAuth2PasswordBearer(tokenUrl='api/v1/admin/login')

def get_current_admin(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(database.get_db)
):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Unauthorized access please login first",
        headers={"WWW-Authenticate": "Bearer"}
    )

    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM],
            options={"require": ["exp", "sub", "type"]}
        )

        if payload.get("type") != "access":
            raise credentials_exception

        username = payload.get("sub")

        if not username:
            raise credentials_exception

    except jwt.InvalidTokenError:
        raise credentials_exception

    stmt = select(Admin).where(Admin.username == username)

    admin = db.execute(stmt).scalars().first()

    if admin is None:
        raise credentials_exception

    return admin