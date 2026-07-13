from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from typing import List

from app.db.database import get_db
from app.schemas.employee import EmployeeCreate, EmployeeUpdate, EmployeeResponse
from app.services.employee_service import EmployeeService

router = APIRouter(prefix="/employees", tags=["Employees"])

@router.post("/", response_model=EmployeeResponse, status_code=status.HTTP_201_CREATED)
def create_employee(employee_data: EmployeeCreate, db: Session = Depends(get_db)):
    """Create a new employee"""
    service = EmployeeService(db)
    try:
        return service.create_employee(employee_data)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/", response_model=List[EmployeeResponse])
def get_all_employees(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    db: Session = Depends(get_db)
):
    """Get all employees with pagination"""
    service = EmployeeService(db)
    return service.get_all_employees(skip, limit)

@router.get("/{employee_id}", response_model=EmployeeResponse)
def get_employee(employee_id: int, db: Session = Depends(get_db)):
    """Get employee by ID"""
    service = EmployeeService(db)
    employee = service.get_employee(employee_id)
    if not employee:
        raise HTTPException(status_code=404, detail=f"Employee with ID {employee_id} not found")
    return employee

@router.get("/by-email/{email}", response_model=EmployeeResponse)
def get_employee_by_email(email: str, db: Session = Depends(get_db)):
    """Get employee by email"""
    service = EmployeeService(db)
    employee = service.get_employee_by_email(email)
    if not employee:
        raise HTTPException(status_code=404, detail=f"Employee with email {email} not found")
    return employee

@router.put("/{employee_id}", response_model=EmployeeResponse)
def update_employee(employee_id: int, employee_data: EmployeeUpdate, db: Session = Depends(get_db)):
    """Update employee"""
    service = EmployeeService(db)
    try:
        employee = service.update_employee(employee_id, employee_data)
        if not employee:
            raise HTTPException(status_code=404, detail=f"Employee with ID {employee_id} not found")
        return employee
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.delete("/{employee_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_employee(employee_id: int, db: Session = Depends(get_db)):
    """Delete employee"""
    service = EmployeeService(db)
    deleted = service.delete_employee(employee_id)
    if not deleted:
        raise HTTPException(status_code=404, detail=f"Employee with ID {employee_id} not found")
    return None

@router.get("/count/", response_model=int)
def get_employee_count(db: Session = Depends(get_db)):
    """Get total number of employees"""
    service = EmployeeService(db)
    return service.count_employees()