# FastAPI – Path Validation, Query Validation & HTTP Status Codes

## 1. Path Parameter Validation

FastAPI provides `Path()` to define validation rules for path parameters.

Path parameters are values passed directly through the URL path.

Example:

```python
from fastapi import Path

@app.get("/books/{book_id}")
async def get_book(book_id: int = Path(gt=0)):
    return {"book_id": book_id}
```

### Explanation

- `Path()` – Defines validation rules for a path parameter.
- `gt=0` – The book ID must be greater than zero.
- `book_id: int` – The parameter must be an integer.

If an invalid value is provided, FastAPI returns a validation error.

## 2. Query Parameter Validation

FastAPI provides `Query()` to define validation rules for query parameters.

Query parameters are passed in the URL after the `?` symbol.

Example:

```python
from fastapi import Query

@app.get("/books/")
async def get_books(book_rating: int = Query(gt=0, le=5)):
    return {"book_rating": book_rating}
```

Example URL:

```text
http://127.0.0.1:8000/books/?book_rating=4
```

### Explanation

- `Query()` – Defines validation rules for query parameters.
- `gt=0` – The rating must be greater than zero.
- `le=5` – The rating must be less than or equal to five.

This allows ratings from 1 to 5.

## 3. Path vs Query vs Field Validation

| Validation | FastAPI / Pydantic | Purpose |
|---|---|---|
| Path validation | `Path()` | Validates URL path parameters |
| Query validation | `Query()` | Validates URL query parameters |
| Field validation | `Field()` | Validates fields in a Pydantic model |

Example:

```python
from fastapi import Path, Query
from pydantic import BaseModel, Field
```
