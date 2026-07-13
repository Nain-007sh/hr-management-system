import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.db.database import SessionLocal
from app.models.user_account import UserAccount
from app.core.security import get_password_hash

db = SessionLocal()

# Delete existing users first
db.query(UserAccount).delete()
db.commit()
print("✅ Old users deleted!")

# Admin User
admin = UserAccount(
    employee_id=17,
    username="ahmad.hassan",
    email="ahmad.hassan@company.com",
    password_hash=get_password_hash("admin123"),
    role="Admin",
    is_active=True
)
db.add(admin)

# Employee User
employee = UserAccount(
    employee_id=18,
    username="fatima.ali",
    email="fatima.ali@company.com",
    password_hash=get_password_hash("employee123"),
    role="Employee",
    is_active=True
)
db.add(employee)

db.commit()
db.close()

print("✅ Users created successfully!")
print("=" * 40)
print("Admin Login:")
print("  Username: ahmad.hassan")
print("  Password: admin123")
print("-" * 40)
print("Employee Login:")
print("  Username: fatima.ali")
print("  Password: employee123")
print("=" * 40)