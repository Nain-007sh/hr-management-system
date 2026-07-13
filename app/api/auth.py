from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.db.database import get_db
from app.schemas.auth import LoginRequest, LoginResponse, UserCreate, UserResponse
from app.services.auth_service import AuthService
from app.core.security import get_current_user, role_required
from app.models.employee import Employee

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/login", response_model=LoginResponse)
def login(login_data: LoginRequest, db: Session = Depends(get_db)):
    """Login user and get JWT token"""
    service = AuthService(db)
    return service.login(login_data)

@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def register_user(
    user_data: UserCreate,
    db: Session = Depends(get_db),
    current_user: Employee = Depends(role_required("Admin"))
):
    """Register a new user (Admin only)"""
    service = AuthService(db)
    return service.create_user(user_data)

@router.get("/me", response_model=UserResponse)
def get_current_user_info(
    current_user: Employee = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get current logged-in user's info"""
    service = AuthService(db)
    user = service.get_user_by_employee_id(current_user.id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@router.get("/users", response_model=List[UserResponse])
def get_all_users(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: Employee = Depends(role_required("Admin"))
):
    """Get all users (Admin only)"""
    service = AuthService(db)
    users = service.auth_repo.get_all(skip, limit)
    return [UserResponse.model_validate(user) for user in users]

@router.get("/users/{user_id}", response_model=UserResponse)
def get_user_by_id(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: Employee = Depends(role_required("Admin"))
):
    """Get user by ID (Admin only)"""
    service = AuthService(db)
    user = service.get_current_user(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user