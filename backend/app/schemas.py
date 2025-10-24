from pydantic import BaseModel
from datetime import datetime
from typing import Optional

# User Schemas
class UserBase(BaseModel):
    name: str
    email: str

class UserCreate(UserBase):
    password: str

class UserLogin(BaseModel):
    email: str
    password: str
    
class UserOut(UserBase):
    id: int
    role: str
    created_at: datetime

    class Config:
        orm_mode = True

# Complaint Schemas
class ComplaintBase(BaseModel):
    title: str
    description: str

class ComplaintCreate(ComplaintBase):
    user_id: int
    department: Optional[str] = None
    priority: Optional[str] = None

class ComplaintOut(ComplaintBase):
    id: int
    department: Optional[str] = None
    priority: Optional[str] = None
    status: str
    created_at: datetime
    user_id: int

    model_config = {"from_attributes": True}
