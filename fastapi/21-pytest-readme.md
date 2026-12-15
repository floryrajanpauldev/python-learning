# FastAPI – Unit Testing and Integration Testing

## 1. What is Testing?

Testing is the process of checking whether our application works as expected.

It helps identify bugs and ensures that changes to the application do not break existing functionality.

### Types of Testing

**Unit Testing**
- Tests individual functions or components independently.
- Example: Test a function that calculates Todo priority.

**Integration Testing**
- Tests how multiple components work together.
- Example: Test a FastAPI endpoint that communicates with the database and returns Todo records.

## 2. What is Pytest?

Pytest is a Python testing framework used to write and run tests.

It makes testing easier by providing:
- Simple test syntax.
- Fixtures for reusable test setup.
- Assertions to verify expected results.
- Detailed error reports when tests fail.

Documentation: https://docs.pytest.org/

## 3. Pytest Basics

Pytest automatically discovers test files and functions using naming conventions.

**File naming:**
- Test files should start with `test_` or end with `_test.py`.
- Test functions should start with `test_`.

Example:

```python
def add(a, b):
    return a + b

def test_add():
    assert add(2, 3) == 5
```

`assert` checks whether the actual result matches the expected result.

Run tests:

```bash
pytest
```

Run a specific file:

```bash
pytest test_main.py
```

Run with detailed output:

```bash
pytest -v
```

## 4. Useful Pytest Features

**Fixtures**

Fixtures provide reusable setup and test data.

```python
import pytest

@pytest.fixture
def sample_data():
    return {"title": "Buy groceries"}

def test_todo(sample_data):
    assert sample_data["title"] == "Buy groceries"
```

**pytest.raises()**

Checks whether a function raises an expected exception.

```python
import pytest

def divide(a, b):
    return a / b

def test_divide():
    with pytest.raises(ZeroDivisionError):
        divide(10, 0)
```

**pytest.mark.parametrize**

Runs the same test with multiple sets of inputs.

```python
import pytest

@pytest.mark.parametrize(
    "a, b, expected",
    [
        (2, 3, 5),
        (4, 5, 9),
        (10, 5, 15)
    ]
)
def test_add(a, b, expected):
    assert a + b == expected
```

## 5. Install Testing Dependencies

Activate your virtual environment and install:

```bash
pip install pytest httpx
```

- `pytest` – Testing framework.
- `httpx` – HTTP client dependency used by FastAPI's `TestClient`.

FastAPI provides `TestClient` for testing API endpoints without starting a live server.

## 6. FastAPI TestClient

Import TestClient:

```python
from fastapi.testclient import TestClient
```

Create a test client using your FastAPI application:

```python
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)
```

Example GET test:

```python
def test_read_root():
    response = client.get("/")

    assert response.status_code == 200
```

- `client.get()` sends a GET request.
- `response.status_code` checks the HTTP status.
- `assert` verifies the expected result.

## 7. Project Structure – Root Package

Organize your project so that application code and test files are separated.

```text
project/
│
├── main.py
├── database.py
├── models.py
│
├── routers/
│   ├── __init__.py
│   ├── auth.py
│   └── todos.py
│
└── tests/
    ├── __init__.py
    ├── conftest.py
    ├── test_main.py
    ├── test_auth.py
    └── test_todos.py
```

- `tests/` contains our test files.
- `__init__.py` makes a directory a Python package.
- `conftest.py` contains shared pytest fixtures.
- `test_main.py` tests the main application.

## 8. Pytest Setup – Database Dependency

For database integration tests, we should use a separate test database rather than modifying our development database.

In FastAPI, we can override the database dependency to use a test database.

Example:

```python
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from main import app
from database import Base, get_db

SQLALCHEMY_DATABASE_URL = "sqlite://"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool
)

TestingSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base.metadata.create_all(bind=engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)
```

**Explanation:**

- Creates a separate in-memory SQLite database for testing.
- Creates tables using SQLAlchemy models.
- Overrides the application's database dependency.
- Uses the test database instead of the development database.
- `StaticPool` keeps the in-memory SQLite database available across connections.

This example assumes your application has a `get_db()` dependency in `database.py` and that your models have been imported before `create_all()`.

## 9. Complete FastAPI Test Example

Suppose we have a root endpoint in `main.py`:

```python
@app.get("/")
def read_root():
    return {"message": "Todo API"}
```

In `tests/test_main.py`:

```python
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_read_root():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {"message": "Todo API"}
```

Run the test:

```bash
pytest -v
```

Expected result:

```text
test_main.py::test_read_root PASSED
```

## 10. Testing POST and GET Endpoints

Example POST endpoint test:

```python
def test_create_todo():
    response = client.post(
        "/todos/",
        json={
            "title": "Buy groceries",
            "description": "Get milk and eggs",
            "priority": 2,
            "complete": False
        }
    )

    assert response.status_code == 201
    assert response.json()["title"] == "Buy groceries"
```

Example GET endpoint test:

```python
def test_read_todos():
    response = client.get("/todos/")

    assert response.status_code == 200
```

These tests should use the test database configured through the dependency override.

The POST example assumes your endpoint accepts this JSON structure and returns status code 201. Adjust the URL and expected response to match your actual Todo router.

## Key Takeaways

- Unit testing checks individual functions.
- Integration testing checks how different application components work together.
- Pytest is a Python testing framework.
- `assert` checks expected results.
- Fixtures provide reusable test setup.
- `pytest.raises()` checks exceptions.
- `pytest.mark.parametrize` tests multiple input combinations.
- FastAPI `TestClient` tests API endpoints.
- `app.dependency_overrides` allows us to replace dependencies during testing.
- Use a separate test database to protect development data.

Documentation:
- Pytest: https://docs.pytest.org/
- FastAPI Testing: https://fastapi.tiangolo.com/tutorial/testing/