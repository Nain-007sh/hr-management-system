from sqlalchemy import Column, Integer, String, Date, Enum, DateTime, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.db.database import Base

class Employee(Base):
    __tablename__ = "employees"

    # Primary Key
    id = Column(Integer, primary_key=True, index=True)
    
    # Identity
    employee_code = Column(String(20), unique=True, nullable=False, index=True)
    
    # Personal Information
    first_name = Column(String(50), nullable=False)
    last_name = Column(String(50), nullable=False)
    email = Column(String(100), unique=True, nullable=False, index=True)
    phone = Column(String(20), nullable=True)
    date_of_birth = Column(Date, nullable=True)
    gender = Column(Enum('Male', 'Female', 'Other'), nullable=True)
    
    # Employment Information
    hire_date = Column(Date, nullable=False)
    employment_status = Column(
        Enum('Active', 'On Leave', 'Resigned', 'Terminated'),
        nullable=False,
        default='Active'
    )
    
    # Foreign Keys (Will be implemented later)
    # department_id = Column(Integer, ForeignKey("departments.id"), nullable=False)
    # position_id = Column(Integer, ForeignKey("positions.id"), nullable=False)
    # manager_id = Column(Integer, ForeignKey("employees.id"), nullable=True)
    
    # For now, we'll keep as simple integers (will connect later)
    department_id = Column(Integer, nullable=True)
    position_id = Column(Integer, nullable=True)
    manager_id = Column(Integer, nullable=True)
    
    # Audit Fields
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships (will be added later when Department/Position models exist)
    # manager = relationship("Employee", remote_side=[id], backref="subordinates")