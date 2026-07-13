from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import date, datetime
from enum import Enum

# Enums for validation
class GenderEnum(str, Enum):
    MALE = "Male"
    FEMALE = "Female"
    OTHER = "Other"

class EmploymentStatusEnum(str, Enum):
    ACTIVE = "Active"
    ON_LEAVE = "On Leave"
    RESIGNED = "Resigned"
    TERMINATED = "Terminated"

# Base Schema (Shared fields)
class EmployeeBase(BaseModel):
    first_name: str = Field(..., min_length=1, max_length=50)
    last_name: str = Field(..., min_length=1, max_length=50)
    email: EmailStr
    phone: Optional[str] = None
    date_of_birth: Optional[date] = None
    gender: Optional[GenderEnum] = None
    hire_date: date
    employment_status: EmploymentStatusEnum = EmploymentStatusEnum.ACTIVE
    department_id: Optional[int] = None
    position_id: Optional[int] = None
    manager_id: Optional[int] = None

# Create Schema (Used for POST requests)
class EmployeeCreate(EmployeeBase):
    employee_code: str = Field(..., min_length=3, max_length=20)
    pass

# Update Schema (Used for PUT requests - all fields optional)
class EmployeeUpdate(BaseModel):
    employee_code: Optional[str] = Field(None, min_length=3, max_length=20)
    first_name: Optional[str] = Field(None, min_length=1, max_length=50)
    last_name: Optional[str] = Field(None, min_length=1, max_length=50)
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    date_of_birth: Optional[date] = None
    gender: Optional[GenderEnum] = None
    hire_date: Optional[date] = None
    employment_status: Optional[EmploymentStatusEnum] = None
    department_id: Optional[int] = None
    position_id: Optional[int] = None
    manager_id: Optional[int] = None

# Response Schema (Used for GET responses)
class EmployeeResponse(EmployeeBase):
    id: int
    employee_code: str
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True