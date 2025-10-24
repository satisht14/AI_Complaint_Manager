# app/main.py

from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from . import models, schemas, crud , utils # Import utils for password verification
from .database import Base, engine, SessionLocal

# ------------------ Database Setup ------------------ #
Base.metadata.create_all(bind=engine)

app = FastAPI(title="AI Complaint Management System")

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ------------------ Register User ------------------ #
@app.post("/register", response_model=schemas.UserOut, status_code=status.HTTP_201_CREATED)
def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
    return crud.create_user(db, user)

# ------------------ Login User ------------------ #
# This is the new section for the login endpoint
@app.post("/login") 
def login(form_data: schemas.UserLogin, db: Session = Depends(get_db)):
    user = crud.get_user_by_email(db, email=form_data.email)
    
    # 1. Check if user exists
    if not user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Incorrect email or password",
        )
    
    # 2. Check password using the utility function
    # Note: The 'utils' module was imported above
    if not utils.verify_password(form_data.password, user.password):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Incorrect email or password",
        )
        
    # In a real-world app, you would generate and return an access token here.
    return {"message": "Login successful", "user_id": user.id, "role": user.role}


# ------------------ Create Complaint ------------------ #
@app.post("/complaints", response_model=schemas.ComplaintOut, status_code=status.HTTP_201_CREATED)
def post_complaint(complaint: schemas.ComplaintCreate, db: Session = Depends(get_db)):
    return crud.create_complaint(db, complaint)

# ------------------ Get All Complaints ------------------ #
@app.get("/complaints", response_model=List[schemas.ComplaintOut])
def list_complaints(db: Session = Depends(get_db)):
    # Assuming you have added the get_complaints function to crud.py
    return crud.get_complaints(db)

# ------------------ Get Complaints By User ------------------ #
@app.get("/users/{user_id}/complaints", response_model=List[schemas.ComplaintOut])
def user_complaints(user_id: int, db: Session = Depends(get_db)):
    return crud.get_user_complaints(db, user_id)