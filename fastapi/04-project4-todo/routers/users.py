from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Path
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session
import models
from database import SessionLocal, engine
from starlette import status
from .auth import bcrypt_context, get_current_user
from models import Users

router = APIRouter(
      prefix="/users",
        tags=["users"],
)
models.Base.metadata.create_all(bind=engine)  # Create the database tables based on the models

# get all todos from the database

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

db_dependency = Annotated[Session, Depends(get_db)]  # Define a dependency for the database session
user_dependency = Annotated[Users, Depends(get_current_user)]

class ChangePasswordRequest(BaseModel):
    password: str = Field(min_length=6)
    new_password: str = Field(min_length=6)

class ChangePhoneNumberRequest(BaseModel):
    phone_number: str = Field(max_length=20)

@router.get("/users", status_code=status.HTTP_200_OK)
async def read_all_users(user: user_dependency, db: db_dependency):
    if user.role != "admin":
        raise HTTPException(status_code=403, detail="Insufficient permissions")
    users = db.query(models.Users).all()
    return users

@router.put("/{user_id}/password", status_code=status.HTTP_200_OK)
async def change_user_password(
    user: user_dependency,
    db: db_dependency,
    password_request: ChangePasswordRequest,
    user_id: int = Path(gt=0),
):
    if user.role != "admin":
        raise HTTPException(status_code=403, detail="Insufficient permissions")
    user_to_update = db.query(models.Users).filter(models.Users.id == user_id).first()
    if user_to_update is None:
        raise HTTPException(status_code=404, detail="User not found")
    if not bcrypt_context.verify(password_request.password, user_to_update.hashed_password):
        raise HTTPException(status_code=400, detail="Current password is incorrect")
    user_to_update.hashed_password = bcrypt_context.hash(password_request.new_password)
    db.commit()
    return {"detail": "Password updated successfully"}

#change phonenumber

@router.put("/phonenumber/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def change_user_phone_number(
    user: user_dependency,
    db: db_dependency,
    request: ChangePhoneNumberRequest,
    user_id: int = Path(gt=0),
):
    if user is None or user.role != "admin":
        raise HTTPException(status_code=403, detail="Insufficient permissions")
    user_model = db.query(models.Users).filter(models.Users.id == user_id).first()
    if user_model is None:
        raise HTTPException(status_code=404, detail="User not found")
    user_model.phone_number = request.phone_number
    db.add(user_model)
    db.commit()