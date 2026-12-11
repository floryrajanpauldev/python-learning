from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Path
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session
import models
from database import SessionLocal, engine
from starlette import status
from .auth import get_current_user
from models import Users

router = APIRouter()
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

class TodoRequest(BaseModel):
    title: str = Field(min_length=3, max_length=50)
    description: str = Field(min_length=3, max_length=100)
    priority: int = Field(gt=0, lt=6)
    complete: bool = Field(default=False)  # False for not completed, True for completed

@router.get("/todos", status_code=status.HTTP_200_OK)
async def read_todos(user: user_dependency, db: db_dependency):
    todos = db.query(models.Todos).filter(models.Todos.owner_id == user.id).all()
    return todos

#get todo by id from the database
@router.get("/todos/{todo_id}", status_code=status.HTTP_200_OK)
async def read_todo(user: user_dependency, db: db_dependency, todo_id: int = Path(gt=0)):
    todo = db.query(models.Todos).filter(models.Todos.id == todo_id)\
        .filter(models.Todos.owner_id == user.id).first()
    if todo is not None:
        return todo
    raise HTTPException(status_code=404, detail="Todo not found")


#title, description, priority, complete

# post a new todo to the database
@router.post("/todos", status_code=status.HTTP_201_CREATED)
async def create_todo(user: user_dependency, db: db_dependency, todo_request: TodoRequest):
    todo_model = models.Todos(**todo_request.model_dump(), owner_id=user.id)
    db.add(todo_model)
    db.commit()
    db.refresh(todo_model)
    return todo_model

#put a todo by id to the database
@router.put("/todos/{todo_id}", status_code=status.HTTP_200_OK)
async def update_todo(
    user: user_dependency,
    db: db_dependency,
    todo_request: TodoRequest,
    todo_id: int = Path(gt=0),

):
    if user is None:
        raise HTTPException(status_code=401, detail="Authentication failed")
    
    todo_model = db.query(models.Todos).filter(
        models.Todos.id == todo_id,
        models.Todos.owner_id == user.id,
    ).first()
    if todo_model is None:
        raise HTTPException(status_code=404, detail="Todo not found")
    todo_model.title = todo_request.title
    todo_model.description = todo_request.description
    todo_model.priority = todo_request.priority
    todo_model.complete = todo_request.complete
    db.add(todo_model)
    db.commit()
    db.refresh(todo_model)
    return todo_model


#delete a todo by id from the database
@router.delete("/todos/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_todo(user: user_dependency, db: db_dependency, todo_id: int = Path(gt=0)):

    if user is None:
        raise HTTPException(status_code=401, detail="Authentication failed")
    
    todo_model = db.query(models.Todos).filter(
        models.Todos.id == todo_id,
        models.Todos.owner_id == user.id,
    ).first()
    if todo_model is None:
        raise HTTPException(status_code=404, detail="Todo not found")
    db.delete(todo_model)
    db.commit()
    return None

