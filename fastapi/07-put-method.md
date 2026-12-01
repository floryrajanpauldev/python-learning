# PUT Method in FastAPI

## 1. What is a PUT Request?

A **PUT request** is used to update an existing resource on the server.

For example, if we want to update an existing book's title, author, or category, we use a PUT request.

- **GET** – Retrieves data.
- **POST** – Creates new data.
- **PUT** – Updates existing data.

## 2. Request Body

A PUT request can contain a request body with the updated information.

Example JSON:

```json
{
    "title": "Python for Beginners",
    "author": "David Brown",
    "category": "Science"
}
```

The frontend sends this updated information to the API.

## 3. Using PUT in FastAPI

FastAPI provides `Body()` to receive information from the HTTP request body.

```python
from fastapi import Body

@app.put("/books/update_book")
async def update_book(updated_book=Body()):
    pass
```

### Explanation

- `@app.put()` – Defines an endpoint that accepts PUT requests.
- `/books/update_book` – The API endpoint URL.
- `updated_book` – Receives the updated book information.
- `Body()` – Tells FastAPI to read the information from the request body.
- `pass` – Placeholder until we write the update logic.

## 4. How PUT Works

1. The frontend sends a PUT request.
2. The request contains the updated book information in its body.
3. FastAPI receives the information using `Body()`.
4. The backend identifies the existing book that needs to be updated.
5. The backend updates the existing book with the new information.

## 5. POST vs PUT

| POST | PUT |
|---|---|
| Creates new data | Updates existing data |
| Commonly adds a new resource | Replaces or updates a resource |
| Uses `@app.post()` | Uses `@app.put()` |
| Often uses `append()` for a list-based example | Finds an existing item and updates it |

## 6. Important Note

In our Books API, we are currently storing books in a Python list (`BOOKS`).

To update a book, we need to identify which existing book should be changed. We can use a unique ID or another identifying value.

Calling `BOOKS.append()` would add another book instead of updating an existing one.

## Key Takeaway

**PUT** is used to update an existing resource. The request body carries the updated information, and the backend identifies and updates the existing resource.
