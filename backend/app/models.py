# app/models.py
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from .database import Base


class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    password = Column(String, nullable=False)
    role = Column(String, default="user")
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationship: one user can have many complaints
    complaints = relationship("Complaint", back_populates="user", cascade="all, delete-orphan")


class Complaint(Base):
    __tablename__ = "complaints"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(String, nullable=False)
    status = Column(String, default="Pending")      # e.g., Pending, Resolved
    department = Column(String, nullable=True)      # optional field
    priority = Column(String, nullable=True)        # optional field
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Foreign key linking complaint to user
    user_id = Column(Integer, ForeignKey("users.id"))
    
    # Relationship back to user
    user = relationship("User", back_populates="complaints")
