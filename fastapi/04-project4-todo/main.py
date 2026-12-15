from pathlib import Path
from typing import Annotated
from fastapi import Depends, FastAPI, HTTPException, Request
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session
import models
from database import SessionLocal, engine
from starlette import status
from routers import auth, todos, admin, users
from fastapi.staticfiles import StaticFiles
from starlette.responses import RedirectResponse

app = FastAPI()

models.Base.metadata.create_all(bind=engine)  # Create the database tables based on the models

app.mount(
    "/static",
    StaticFiles(directory=str(Path(__file__).parent / "static")),
    name="static",
)

@app.get("/")
async def redirect_home(request: Request, db: auth.db_dependency):
    token = request.cookies.get("access_token")
    if not token:
        return RedirectResponse(
            url="/auth/login-page",
            status_code=status.HTTP_303_SEE_OTHER,
        )

    try:
        await auth.get_current_user(token, db)
    except HTTPException as exc:
        if exc.status_code != status.HTTP_401_UNAUTHORIZED:
            raise
        response = RedirectResponse(
            url="/auth/login-page",
            status_code=status.HTTP_303_SEE_OTHER,
        )
        response.delete_cookie(key="access_token")
        return response

    return RedirectResponse(
        url="/todos/todo-page",
        status_code=status.HTTP_303_SEE_OTHER,
    )

@app.get("/health", status_code=status.HTTP_200_OK)
def health_check():
    return {"status": "Healthy"}

app.include_router(auth.router)  # Include the auth router in the main application
app.include_router(todos.router)  # Include the todos router in the main application
app.include_router(admin.router)  # Include the admin router in the main application
app.include_router(users.router)  # Include the users router in the main application

