from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Path
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session
import models
from database import SessionLocal, engine
from starlette import status
from .auth import get_current_user
from models import Users

router = APIRouter(
      prefix="/admin",
        tags=["admin"],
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



@router.get("/todo", status_code=status.HTTP_200_OK)
async def read_all_todos(user: user_dependency, db: db_dependency):
    if user.role != "admin":
        raise HTTPException(status_code=403, detail="Insufficient permissions")
    todos = db.query(models.Todos).all()
    return todos

@router.delete("/todo/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_todo(user: user_dependency, db: db_dependency, todo_id: int = Path(gt=0)):
        if user.role != "admin":
            raise HTTPException(status_code=403, detail="Insufficient permissions")
        todo = db.query(models.Todos).filter(models.Todos.id == todo_id).first()
        if todo is None:
            raise HTTPException(status_code=404, detail="Todo not found")
        db.delete(todo)
        db.commit()
        return {"detail": "Todo deleted successfully"}