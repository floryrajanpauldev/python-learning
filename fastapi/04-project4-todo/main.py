from typing import Annotated
from fastapi import Depends, FastAPI, HTTPException, Path
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session
import models
from database import SessionLocal, engine
from starlette import status

from routers import auth, todos, admin, users

app = FastAPI()

models.Base.metadata.create_all(bind=engine)  # Create the database tables based on the models

@app.get("/health", status_code=status.HTTP_200_OK)
def health_check():
    return {"status": "Healthy"}

app.include_router(auth.router)  # Include the auth router in the main application
app.include_router(todos.router)  # Include the todos router in the main application
app.include_router(admin.router)  # Include the admin router in the main application
app.include_router(users.router)  # Include the users router in the main application

