from pydantic import BaseModel, EmailStr
from typing import Optional
from enum import Enum

class UserRole(str, Enum):
    ADMIN = "Admin"
    EMPLOYEE = "Employee"

class LoginRequest(BaseModel):
    username: str
    password: str

class LoginResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user_id: int
    employee_id: int
    username: str
    email: str
    role: UserRole

class UserCreate(BaseModel):
    employee_id: int
    username: str
    email: EmailStr
    password: str
    role: UserRole = UserRole.EMPLOYEE

class UserResponse(BaseModel):
    id: int
    employee_id: int
    username: str
    email: str
    role: UserRole
    is_active: bool
    created_at: str
    
    class Config:
        from_attributes = True

class UserUpdate(BaseModel):
    username: Optional[str] = None
    email: Optional[EmailStr] = None
    password: Optional[str] = None
    role: Optional[UserRole] = None
    is_active: Optional[bool] = None