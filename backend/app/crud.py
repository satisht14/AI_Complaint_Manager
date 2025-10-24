# app/crud.py
from fastapi import HTTPException
from sqlalchemy.orm import Session
from . import models, schemas
from . import utils
def create_user(db: Session, user: schemas.UserCreate):
    # Check if email already exists
    existing_user = db.query(models.User).filter(models.User.email == user.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    hashed_password = utils.hash_password(user.password)
    new_user = models.User(
        name=user.name,
        email=user.email,
        password=hashed_password
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user
def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()
# app/crud.py

def create_complaint(db, complaint: schemas.ComplaintCreate):
    new_complaint = models.Complaint(
        title=complaint.title,
        description=complaint.description,
        user_id=complaint.user_id
    )
    db.add(new_complaint)
    db.commit()
    db.refresh(new_complaint)
    return new_complaint


# app/crud.py (Snippet)
def get_user_complaints(db: Session, user_id: int):
    return db.query(models.Complaint).filter(models.Complaint.user_id == user_id).all()