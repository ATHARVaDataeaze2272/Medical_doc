# from sqlalchemy.orm import Session
# from app.models.user import User
# from app.schemas.user import UserCreate
# from app.utils.security import verify_password, get_password_hash
# from typing import Optional

# class AuthService:
#     @staticmethod
#     def authenticate_user(db: Session, email: str, password: str) -> Optional[User]:
#         user = db.query(User).filter(User.email == email).first()
#         if not user:
#             return None
#         if not verify_password(password, user.hashed_password):
#             return None
#         return user
    
#     @staticmethod
#     def create_user(db: Session, user: UserCreate) -> User:
#         hashed_password = get_password_hash(user.password)
#         db_user = User(
#             email=user.email,
#             first_name=user.first_name,
#             last_name=user.last_name,
#             hashed_password=hashed_password,
#             is_doctor=user.is_doctor,
#             phone=user.phone,
#             specialization=user.specialization
#         )
#         db.add(db_user)
#         db.commit()
#         db.refresh(db_user)
#         return db_user
    
#     @staticmethod
#     def get_user_by_email(db: Session, email: str) -> Optional[User]:
#         return db.query(User).filter(User.email == email).first()

# auth_service = AuthService()




from sqlalchemy.orm import Session
from app.models.user import User
from app.schemas.user import UserCreate
from app.utils.security import hash_password, verify_password

class AuthService:

    def get_user_by_email(self, db: Session, email: str):
        return db.query(User).filter(User.email == email).first()

    def create_user(self, db: Session, user: UserCreate):
        db_user = User(
            email=user.email,
            first_name=user.first_name,
            last_name=user.last_name,
            hashed_password=hash_password(user.password),
            is_doctor=user.is_doctor,
            phone=user.phone,
            specialization=user.specialization
        )

        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        return db_user


    def authenticate_user(self, db: Session, email: str, password: str):
        user = self.get_user_by_email(db, email)
        if not user:
            return None
        if not verify_password(password, user.hashed_password):
            return None
        return user

auth_service = AuthService()
