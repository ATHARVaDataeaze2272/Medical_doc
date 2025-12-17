from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

class UserBase(BaseModel):
    email: EmailStr
    first_name: str
    last_name: str
    is_doctor: bool = True
    phone: Optional[str] = None
    specialization: Optional[str] = None



class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserCreate(BaseModel):
    email: EmailStr
    password: str
    first_name: str
    last_name: str
    is_doctor: bool = False
    phone: Optional[str] = None
    specialization: Optional[str] = None

class UserResponse(BaseModel):
    id: int
    email: str
    is_doctor: bool
    first_name: str | None = None
    last_name: str | None = None

    class Config:
        orm_mode = True


class Token(BaseModel):
    access_token: str
    token_type: str
    user: UserResponse