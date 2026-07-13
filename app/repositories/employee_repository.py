from sqlalchemy.orm import Session
from typing import Optional, List
from app.models.employee import Employee
from app.schemas.employee import EmployeeCreate, EmployeeUpdate

class EmployeeRepository:
    def __init__(self, db: Session):
        self.db = db
    
    def create(self, employee_data: EmployeeCreate) -> Employee:
        """Create a new employee"""
        db_employee = Employee(**employee_data.model_dump())
        self.db.add(db_employee)
        self.db.commit()
        self.db.refresh(db_employee)
        return db_employee
    
    def get_by_id(self, employee_id: int) -> Optional[Employee]:
        """Get employee by ID"""
        return self.db.query(Employee).filter(Employee.id == employee_id).first()
    
    def get_by_email(self, email: str) -> Optional[Employee]:
        """Get employee by email"""
        return self.db.query(Employee).filter(Employee.email == email).first()
    
    def get_by_employee_code(self, employee_code: str) -> Optional[Employee]:
        """Get employee by employee code"""
        return self.db.query(Employee).filter(Employee.employee_code == employee_code).first()
    
    def get_all(self, skip: int = 0, limit: int = 100) -> List[Employee]:
        """Get all employees with pagination"""
        return self.db.query(Employee).offset(skip).limit(limit).all()
    
    def update(self, employee_id: int, employee_data: EmployeeUpdate) -> Optional[Employee]:
        """Update employee"""
        db_employee = self.get_by_id(employee_id)
        if db_employee:
            update_data = employee_data.model_dump(exclude_unset=True)
            for field, value in update_data.items():
                setattr(db_employee, field, value)
            self.db.commit()
            self.db.refresh(db_employee)
        return db_employee
    
    def delete(self, employee_id: int) -> bool:
        """Delete employee"""
        db_employee = self.get_by_id(employee_id)
        if db_employee:
            self.db.delete(db_employee)
            self.db.commit()
            return True
        return False
    
    def count(self) -> int:
        """Count total employees"""
        return self.db.query(Employee).count()