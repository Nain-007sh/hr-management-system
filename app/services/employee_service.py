from sqlalchemy.orm import Session
from typing import Optional, List
from app.repositories.employee_repository import EmployeeRepository
from app.schemas.employee import EmployeeCreate, EmployeeUpdate, EmployeeResponse

class EmployeeService:
    def __init__(self, db: Session):
        self.db = db
        self.repository = EmployeeRepository(db)
    
    def create_employee(self, employee_data: EmployeeCreate) -> EmployeeResponse:
        """Create a new employee"""
        # Check if employee_code already exists
        existing = self.repository.get_by_employee_code(employee_data.employee_code)
        if existing:
            raise ValueError(f"Employee with code {employee_data.employee_code} already exists")
        
        # Check if email already exists
        existing_email = self.repository.get_by_email(employee_data.email)
        if existing_email:
            raise ValueError(f"Employee with email {employee_data.email} already exists")
        
        db_employee = self.repository.create(employee_data)
        return EmployeeResponse.model_validate(db_employee)
    
    def get_employee(self, employee_id: int) -> Optional[EmployeeResponse]:
        """Get employee by ID"""
        db_employee = self.repository.get_by_id(employee_id)
        if db_employee:
            return EmployeeResponse.model_validate(db_employee)
        return None
    
    def get_employee_by_email(self, email: str) -> Optional[EmployeeResponse]:
        """Get employee by email"""
        db_employee = self.repository.get_by_email(email)
        if db_employee:
            return EmployeeResponse.model_validate(db_employee)
        return None
    
    def get_all_employees(self, skip: int = 0, limit: int = 100) -> List[EmployeeResponse]:
        """Get all employees with pagination"""
        db_employees = self.repository.get_all(skip, limit)
        return [EmployeeResponse.model_validate(emp) for emp in db_employees]
    
    def update_employee(self, employee_id: int, employee_data: EmployeeUpdate) -> Optional[EmployeeResponse]:
        """Update employee"""
        # Check if employee exists
        existing = self.repository.get_by_id(employee_id)
        if not existing:
            return None
        
        # If email is being updated, check it doesn't conflict
        if employee_data.email:
            existing_email = self.repository.get_by_email(employee_data.email)
            if existing_email and existing_email.id != employee_id:
                raise ValueError(f"Employee with email {employee_data.email} already exists")
        
        # If employee_code is being updated, check it doesn't conflict
        if employee_data.employee_code:
            existing_code = self.repository.get_by_employee_code(employee_data.employee_code)
            if existing_code and existing_code.id != employee_id:
                raise ValueError(f"Employee with code {employee_data.employee_code} already exists")
        
        db_employee = self.repository.update(employee_id, employee_data)
        if db_employee:
            return EmployeeResponse.model_validate(db_employee)
        return None
    
    def delete_employee(self, employee_id: int) -> bool:
        """Delete employee"""
        return self.repository.delete(employee_id)
    
    def count_employees(self) -> int:
        """Count total employees"""
        return self.repository.count()