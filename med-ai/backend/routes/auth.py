from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from datetime import timedelta
from ..app.core.database import get_db
from ..app.core.security import (
    verify_password, get_password_hash, create_access_token, create_refresh_token
)
from ..models.user import User

router = APIRouter(prefix="/auth", tags=["authentication"])
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

@router.post("/login")
async def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(User.email == form_data.username).first()
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password"
        )
    
    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="User account is inactive"
        )
    
    access_token = create_access_token(data={"sub": str(user.id)})
    refresh_token = create_refresh_token(data={"sub": str(user.id)})
    
    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "user": {
            "id": str(user.id),
            "email": user.email,
            "first_name": user.first_name,
            "last_name": user.last_name,
            "created_at": user.created_at.isoformat(),
            "subscription_expiry": user.subscription_expiry.isoformat() if user.subscription_expiry else None,
            "is_active": user.is_active
        }
    }

@router.post("/register")
async def register(
    email: str,
    password: str,
    first_name: str,
    last_name: str,
    db: Session = Depends(get_db)
):
    existing_user = db.query(User).filter(User.email == email).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    hashed_password = get_password_hash(password)
    new_user = User(
        email=email,
        hashed_password=hashed_password,
        first_name=first_name,
        last_name=last_name
    )
    
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    # Create tokens
    access_token = create_access_token(data={"sub": str(new_user.id)})
    refresh_token = create_refresh_token(data={"sub": str(new_user.id)})
    
    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "user": {
            "id": str(new_user.id),
            "email": new_user.email,
            "first_name": new_user.first_name,
            "last_name": new_user.last_name,
            "created_at": new_user.created_at.isoformat(),
            "subscription_expiry": None,
            "is_active": new_user.is_active
        }
    }

@router.post("/forgot-password")
async def forgot_password(email: str):
    # In production, send email with reset token
    return {"message": "Password reset email sent"}

@router.post("/reset-password")
async def reset_password(token: str, password: str):
    # In production, verify token and reset password
    return {"message": "Password reset successful"}

@router.post("/refresh")
async def refresh_token(refresh_token: str):
    from ..app.core.security import verify_token
    
    payload = verify_token(refresh_token, token_type="refresh")
    if not payload:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid refresh token"
        )
    
    new_access_token = create_access_token(data={"sub": payload.get("sub")})
    new_refresh_token = create_refresh_token(data={"sub": payload.get("sub")})
    
    return {
        "access_token": new_access_token,
        "refresh_token": new_refresh_token
    }