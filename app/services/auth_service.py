from sqlalchemy.orm import Session
from typing import Optional
from fastapi import HTTPException, status

from app.repositories.auth_repository import AuthRepository
from app.repositories.employee_repository import EmployeeRepository
from app.schemas.auth import LoginRequest, UserCreate, LoginResponse, UserResponse
from app.core.security import verify_password, create_access_token, get_password_hash
from app.models.user_account import UserAccount

class AuthService:
    def __init__(self, db: Session):
        self.db = db
        self.auth_repo = AuthRepository(db)
        self.employee_repo = EmployeeRepository(db)
    
    def login(self, login_data: LoginRequest) -> LoginResponse:
        """Authenticate user and return JWT token"""
        # Find user by username
        user = self.auth_repo.get_by_username(login_data.username)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid username or password"
            )
        
        # Check if user is active
        if not user.is_active:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="User account is disabled"
            )
        
        # Verify password
        if not verify_password(login_data.password, user.password_hash):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid username or password"
            )
        
        # Create JWT token
        token_data = {"sub": user.id, "role": user.role}
        access_token = create_access_token(data=token_data)
        
        return LoginResponse(
            access_token=access_token,
            token_type="bearer",
            user_id=user.id,
            employee_id=user.employee_id,
            username=user.username,
            email=user.email,
            role=user.role
        )
    
    def create_user(self, user_data: UserCreate) -> UserResponse:
        """Create new user account"""
        # Check if employee exists
        employee = self.employee_repo.get_by_id(user_data.employee_id)
        if not employee:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Employee with ID {user_data.employee_id} not found"
            )
        
        # Check if username exists
        existing = self.auth_repo.get_by_username(user_data.username)
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Username already exists"
            )
        
        # Check if email exists
        existing_email = self.auth_repo.get_by_email(user_data.email)
        if existing_email:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already exists"
            )
        
        # Check if employee already has account
        existing_employee = self.auth_repo.get_by_employee_id(user_data.employee_id)
        if existing_employee:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Employee already has a user account"
            )
        
        # Create user
        db_user = self.auth_repo.create(user_data)
        return UserResponse.model_validate(db_user)
    
    def get_current_user(self, user_id: int) -> Optional[UserResponse]:
        """Get user by ID"""
        user = self.auth_repo.get_by_id(user_id)
        if user:
            return UserResponse.model_validate(user)
        return None
    
    def get_user_by_employee_id(self, employee_id: int) -> Optional[UserResponse]:
        """Get user by employee ID"""
        user = self.auth_repo.get_by_employee_id(employee_id)
        if user:
            return UserResponse.model_validate(user)
        return None