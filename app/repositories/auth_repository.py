from sqlalchemy.orm import Session
from typing import Optional
from app.models.user_account import UserAccount
from app.schemas.auth import UserCreate

class AuthRepository:
    def __init__(self, db: Session):
        self.db = db
    
    def get_by_username(self, username: str) -> Optional[UserAccount]:
        """Get user by username"""
        return self.db.query(UserAccount).filter(UserAccount.username == username).first()
    
    def get_by_email(self, email: str) -> Optional[UserAccount]:
        """Get user by email"""
        return self.db.query(UserAccount).filter(UserAccount.email == email).first()
    
    def get_by_employee_id(self, employee_id: int) -> Optional[UserAccount]:
        """Get user by employee ID"""
        return self.db.query(UserAccount).filter(UserAccount.employee_id == employee_id).first()
    
    def get_by_id(self, user_id: int) -> Optional[UserAccount]:
        """Get user by ID"""
        return self.db.query(UserAccount).filter(UserAccount.id == user_id).first()
    
    def create(self, user_data: UserCreate) -> UserAccount:
        """Create new user account"""
        from app.core.security import get_password_hash
        
        db_user = UserAccount(
            employee_id=user_data.employee_id,
            username=user_data.username,
            email=user_data.email,
            password_hash=get_password_hash(user_data.password),
            role=user_data.role
        )
        self.db.add(db_user)
        self.db.commit()
        self.db.refresh(db_user)
        return db_user
    
    def update_password(self, user_id: int, new_password: str) -> Optional[UserAccount]:
        """Update user password"""
        from app.core.security import get_password_hash
        
        user = self.get_by_id(user_id)
        if user:
            user.password_hash = get_password_hash(new_password)
            self.db.commit()
            self.db.refresh(user)
        return user
    
    def update_role(self, user_id: int, new_role: str) -> Optional[UserAccount]:
        """Update user role"""
        user = self.get_by_id(user_id)
        if user:
            user.role = new_role
            self.db.commit()
            self.db.refresh(user)
        return user
    
    def toggle_active(self, user_id: int) -> Optional[UserAccount]:
        """Toggle user active status"""
        user = self.get_by_id(user_id)
        if user:
            user.is_active = not user.is_active
            self.db.commit()
            self.db.refresh(user)
        return user
    
    def get_all(self, skip: int = 0, limit: int = 100):
        """Get all users"""
        return self.db.query(UserAccount).offset(skip).limit(limit).all()