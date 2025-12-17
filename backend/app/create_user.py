from app.database import SessionLocal
from app.models.user import User
from app.utils.security import hash_password

EMAIL = "doctor@example.com"
PASSWORD = "Test@123"
IS_DOCTOR = True

db = SessionLocal()

# delete if exists
existing = db.query(User).filter(User.email == EMAIL).first()
if existing:
    db.delete(existing)
    db.commit()

# create fresh user
user = User(
    email=EMAIL,
    hashed_password=hash_password(PASSWORD),
    is_doctor=IS_DOCTOR
)

db.add(user)
db.commit()
db.refresh(user)

print("User created successfully:")
print("Email:", EMAIL)
print("Password:", PASSWORD)
