# FastAPI – Routers (APIRouter)

## 1. Why use routers?

As an application grows, keeping all API endpoints in `main.py` becomes difficult to maintain.

FastAPI provides `APIRouter` to organize endpoints into separate files.

For example:
- `main.py` – Main FastAPI application.
- `auth.py` – Authentication endpoints.
- `todos.py` – Todo CRUD endpoints.

Each router manages its own API routes, while the main application brings them together.

## 2. Create a routers folder

Create a folder named `routers` and move `auth.py` inside it.

Project structure:

```text
project/
│
├── main.py
├── database.py
├── models.py
│
└── routers/
    ├── __init__.py
    ├── auth.py
    └── todos.py
```

The `__init__.py` file makes the folder a Python package.

## 3. Create a router in auth.py

Import `APIRouter` from FastAPI.

```python
from fastapi import APIRouter

router = APIRouter()

@router.get("/auth")
async def authentication():
    return {"message": "Authentication route"}
```

`APIRouter()` creates a router that can hold API endpoints.

Instead of using `app.get()`, we use `router.get()`.

## 4. Include the router in main.py

Import the routers and register them with the main FastAPI application.

```python
from fastapi import FastAPI
from routers import auth, todos

app = FastAPI()

app.include_router(auth.router)
app.include_router(todos.router)
```

`app.include_router()` connects the endpoints defined in each router to the main FastAPI application.

## 5. Create todos.py

Create a new file named `todos.py` inside the `routers` folder.

Move the Todo API endpoints from `main.py` into `todos.py`.

Replace:

```python
@app.get("/todos")
```

With:

```python
@router.get("/todos")
```

Also replace the other `@app` decorators with `@router`.

Import and create the router:

```python
from fastapi import APIRouter

router = APIRouter()
```

## Key Takeaways

- `APIRouter` helps organize API endpoints into separate modules.
- Each router can manage its own API routes.
- `router.get()`, `router.post()`, `router.put()`, and `router.delete()` define endpoints.
- `app.include_router()` registers a router with the main FastAPI application.
- We use one FastAPI application, not a separate FastAPI instance for every router.

**Documentation:** [FastAPI – Bigger Applications and APIRouter](https://fastapi.tiangolo.com/tutorial/bigger-applications/)