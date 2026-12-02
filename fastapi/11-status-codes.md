
## 1. HTTP Status Codes

HTTP status codes communicate the result of an HTTP request between the client and server.

There are five main categories.

| Status Code | Category | Meaning |
|---|---|---|
| 1xx | Informational | Request received; processing continues |
| 2xx | Success | Request successfully processed |
| 3xx | Redirection | Further action is required |
| 4xx | Client Error | Problem with the client's request |
| 5xx | Server Error | Server failed to fulfill a valid request |

## 2. Common HTTP Status Codes

| Code | Name | Description |
|---|---|---|
| 200 | OK | Request successful |
| 201 | Created | Resource successfully created |
| 204 | No Content | Request successful; no response body |
| 301 | Moved Permanently | Resource permanently moved |
| 302 | Found | Temporary redirection |
| 400 | Bad Request | Invalid client request |
| 401 | Unauthorized | Authentication required or failed |
| 403 | Forbidden | Client is not allowed to access the resource |
| 404 | Not Found | Resource not found |
| 422 | Unprocessable Content | Request validation failed |
| 500 | Internal Server Error | Unexpected server error |
| 503 | Service Unavailable | Server temporarily unavailable |

## 3. Using Status Codes in FastAPI

FastAPI provides the `status` module with predefined HTTP status code constants.

Example:

```python
from fastapi import FastAPI, status

@app.post(
    "/books/create_book",
    status_code=status.HTTP_201_CREATED
)
async def create_book(new_book: BookRequest):
    book = Book(**new_book.model_dump())
    BOOKS.append(book)
    return book
```

### Explanation

- `status` – Provides predefined HTTP status code constants.
- `HTTP_201_CREATED` – Indicates that a new resource was successfully created.
- `status_code` – Specifies the HTTP status code returned by the endpoint.

## 4. Common Status Codes for CRUD Operations

| Operation | HTTP Method | Common Status Code |
|---|---|---|
| Retrieve a book | GET | 200 OK |
| Create a book | POST | 201 Created |
| Update a book | PUT | 200 OK |
| Delete a book | DELETE | 204 No Content |

The appropriate status code depends on the endpoint's behavior. For example, a DELETE endpoint may return 200 if it sends a response body or 204 if it returns no content.

## Key Takeaway

- `Path()` validates path parameters.
- `Query()` validates query parameters.
- `Field()` validates Pydantic model fields.
- HTTP status codes communicate the result of a request.
- FastAPI's `status` module provides predefined status code constants.

