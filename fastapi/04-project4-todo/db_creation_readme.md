# SQLAlchemy – Database Setup and Table Creation

SQLAlchemy is a Python SQL toolkit and Object Relational Mapper (ORM) that allows us to interact with databases using Python objects.

## Step 1: Install SQLAlchemy

```bash
pip install sqlalchemy
```

## Step 2: Create database.py

Configure the database URL and create the database engine.

```python
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base

SQLALCHEMY_DATABASE_URL = "sqlite:///./todos.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False}
)

Base = declarative_base()
```

- **Database URL:** Specifies the database location.
- **create_engine():** Creates the SQLAlchemy engine.
- **Base:** Provides the base class for defining database models.

## Step 3: Create models.py

Define the database table structure using Python classes.

```python
from sqlalchemy import Column, Integer, String
from database import Base

class Todos(Base):
    __tablename__ = "todos"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    description = Column(String)
```

- Each Python class represents a database table.
- Each class attribute represents a database column.
- `__tablename__` specifies the table name.

## Step 4: Create main.py

Import the database engine, Base, and models. Then create the database tables.

```python
from database import engine, Base
import models

Base.metadata.create_all(bind=engine)
```

`create_all()` creates the tables defined in the models if they do not already exist.

## Step 5: Run the Application

Start the FastAPI application using Uvicorn:

```bash
uvicorn main:app --reload
```

- `main` refers to the `main.py` file.
- `app` refers to the FastAPI application instance.
- `--reload` automatically restarts the server when code changes.

## Result

When the application starts, SQLAlchemy connects to the SQLite database and creates the required tables.

The `todos.db` file is created in the project directory if it does not already exist.

## Project Structure

```text
project/
│
├── database.py
├── models.py
├── main.py
└── todos.db
```

## Remember

1. `database.py` – Configure the database connection and engine.
2. `models.py` – Define database tables using Python classes.
3. `main.py` – Import models and create database tables.
4. `uvicorn` – Run the FastAPI application.

**Flow:**

Install SQLAlchemy → Configure Database → Define Models → Create Tables → Run FastAPI → `todos.db` created.