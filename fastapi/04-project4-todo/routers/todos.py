from pathlib import Path as FilePath
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Path, Request, status
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session
import models
from database import SessionLocal, engine
from starlette import status
from .auth import get_current_user
from models import Todos, Users
from fastapi.templating import Jinja2Templates
from starlette.responses import RedirectResponse

router = APIRouter(
    prefix='/todos',
    tags=['todos']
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

templates = Jinja2Templates(
    directory=str(FilePath(__file__).resolve().parent.parent / "templates")
)

class TodoRequest(BaseModel):
    title: str = Field(min_length=3, max_length=50)
    description: str = Field(min_length=3, max_length=100)
    priority: int = Field(gt=0, lt=6)
    complete: bool = Field(default=False)  # False for not completed, True for completed

def redirect_to_login():
    redirect_response = RedirectResponse(
            url="/auth/login-page",
            status_code=status.HTTP_303_SEE_OTHER,
        )
    redirect_response.delete_cookie(key="access_token")
    return redirect_response


### Pages ###
@router.get("/todo-page")
async def render_todo_page(request: Request, db: db_dependency):
    token = request.cookies.get("access_token")
    if not token:
        return redirect_to_login()

    try:
        user = await get_current_user(token, db)
    except HTTPException as exc:
        if exc.status_code != status.HTTP_401_UNAUTHORIZED:
            raise
        return redirect_to_login()

    todos = db.query(Todos).filter(Todos.owner_id == user.id).all()
    return templates.TemplateResponse(
        request=request,
        name="todo.html",
        context={"request": request, "todos": todos, "user": user},
    )

@router.get('/add-todo-page')
async def render_add_todo_page(request: Request, db: db_dependency):
    token = request.cookies.get("access_token")
    if not token:
        return redirect_to_login()

    try:
        user = await get_current_user(token, db)
    except HTTPException as exc:
        if exc.status_code != status.HTTP_401_UNAUTHORIZED:
            raise
        return redirect_to_login()

    return templates.TemplateResponse(
        request=request,
        name="add-todo.html",
        context={"request": request, "user": user},
    )

@router.get("/edit-todo-page/{todo_id}")
async def render_edit_todo_page(
    request: Request,
    db: db_dependency,
    todo_id: int = Path(gt=0),
):
    token = request.cookies.get("access_token")
    if not token:
        return redirect_to_login()

    try:
        user = await get_current_user(token, db)
    except HTTPException as exc:
        if exc.status_code != status.HTTP_401_UNAUTHORIZED:
            raise
        return redirect_to_login()

    todo = db.query(Todos).filter(
        Todos.id == todo_id,
        Todos.owner_id == user.id,
    ).first()
    if todo is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found",
        )

    return templates.TemplateResponse(
        request=request,
        name="edit-todo.html",
        context={"request": request, "todo": todo, "user": user},
    )


### Endpoitns ###

@router.get("/", status_code=status.HTTP_200_OK)
async def read_todos(user: user_dependency, db: db_dependency):
    todos = db.query(models.Todos).filter(models.Todos.owner_id == user.id).all()
    return todos

#get todo by id from the database
@router.get("/{todo_id}", status_code=status.HTTP_200_OK)
async def read_todo(user: user_dependency, db: db_dependency, todo_id: int = Path(gt=0)):
    todo = db.query(models.Todos).filter(models.Todos.id == todo_id)\
        .filter(models.Todos.owner_id == user.id).first()
    if todo is not None:
        return todo
    raise HTTPException(status_code=404, detail="Todo not found")


#title, description, priority, complete

# post a new todo to the database
@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_todo(user: user_dependency, db: db_dependency, todo_request: TodoRequest):
    todo_model = models.Todos(**todo_request.model_dump(), owner_id=user.id)
    db.add(todo_model)
    db.commit()
    db.refresh(todo_model)
    return todo_model

#put a todo by id to the database
@router.put("/{todo_id}", status_code=status.HTTP_200_OK)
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
@router.delete("/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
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

