# POST Request in FastAPI

## 1. What is a POST Request?

A **POST request** is used to create new data on the server.

For example, when adding a new book to our Books API, we use a POST request.

- **GET** – Retrieves data from the server.
- **POST** – Creates new data on the server.

Unlike GET requests, POST requests commonly send additional information through the HTTP request body.

## 2. Request Body

The request body contains the data that we want to send to the API.

Example JSON data:

```json
{
    "title": "Python for Beginners",
    "author": "David Brown",
    "category": "Science"
}
```

The frontend sends this information to the API using a POST request.

## 3. Using Body() in FastAPI

FastAPI provides `Body()` to indicate that a parameter should receive data from the HTTP request body.

```python
from fastapi import Body

@app.post("/books/create_book")
async def create_book(new_book=Body()):
    BOOKS.append(new_book)
```

### Explanation

- `@app.post()` – Defines an endpoint that accepts POST requests.
- `/books/create_book` – The API endpoint URL.
- `new_book` – Receives the incoming book data.
- `Body()` – Tells FastAPI to read the data from the request body.
- `BOOKS.append(new_book)` – Adds the new book to the BOOKS list.

## 4. How It Works

1. The frontend sends a POST request to the API.
2. The book information is included in the request body as JSON.
3. FastAPI receives the JSON data through `Body()`.
4. The function receives the data in the `new_book` parameter.
5. `append()` adds the new book to the `BOOKS` list.

## 5. POST vs GET

| GET | POST |
|---|---|
| Retrieves data | Creates data |
| Usually does not need a request body | Commonly sends data in a request body |
| Parameters can be passed through the URL | Data is commonly sent in the body |
| Uses `@app.get()` | Uses `@app.post()` |

## 6. Important Note

In this example, books are stored in a Python list (`BOOKS`).

The newly created book is stored in memory. It will not persist after the application restarts.

A database can be used later to store data permanently.

## Key Takeaway

**POST** is used to create data, and `Body()` tells FastAPI to receive the incoming information from the HTTP request body.
