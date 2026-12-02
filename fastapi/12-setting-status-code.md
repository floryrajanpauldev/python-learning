# FastAPI – Explicitly Setting HTTP Status Codes

## 1. What are HTTP Status Codes?

HTTP status codes tell the client whether an API request was successful, redirected, or resulted in an error.

In FastAPI, we can explicitly specify the response status code using the `status_code` parameter in the route decorator.

We can import the `status` module:

```python
from fastapi import FastAPI, status
```

## 2. Common HTTP Success Status Codes

| Status Code | Name | Meaning |
|---|---|---|
| 200 | OK | Request completed successfully. |
| 201 | Created | A new resource was successfully created. |
| 204 | No Content | Request completed successfully, but there is no response body. |

## 3. Using Status Code 200 – OK

**200 OK** indicates that the request was successful.

It is commonly used for GET and PUT requests.

Example – GET:

```python
@app.get("/books", status_code=status.HTTP_200_OK)
async def get_books():
    return BOOKS
```

Example – PUT:

```python
@app.put("/books/update_book", status_code=status.HTTP_200_OK)
async def update_book(updated_book=Body()):
    # Update existing book
    return {"message": "Book updated successfully"}
```

**Note:** FastAPI already uses 200 as the default success status code for GET and PUT. Explicitly specifying it is optional.

## 4. Using Status Code 201 – Created

**201 Created** indicates that a new resource was successfully created.

It is commonly used with POST requests.

Example:

```python
@app.post(
    "/books/create_book",
    status_code=status.HTTP_201_CREATED
)
async def create_book(new_book: BookRequest):
    book = Book(**new_book.model_dump())
    BOOKS.append(book)
    return book
```

Here:
- `@app.post()` handles the POST request.
- `HTTP_201_CREATED` sets the response status to 201.
- The new book is added to the BOOKS list.
- The created book is returned in the response body.

## 5. Using Status Code 204 – No Content

**204 No Content** indicates that the request was successful, but the server does not return a response body.

It is commonly used with DELETE requests.

Example:

```python
@app.delete(
    "/books/delete_book/{book_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
async def delete_book(book_id: int):
    for index, book in enumerate(BOOKS):
        if book.id == book_id:
            BOOKS.pop(index)
            return
```

Here:
- `@app.delete()` handles the DELETE request.
- `HTTP_204_NO_CONTENT` sets the response status to 204.
- `BOOKS.pop(index)` removes the matching book.
- `return` without a value sends no response body.

**Important:** A 204 response must not contain a response body. If you want to return a success message, use 200 instead.

## 6. Summary – Which Status Code Should We Use?

| HTTP Method | Common Status Code | Purpose |
|---|---|---|
| GET | 200 OK | Retrieve data |
| POST | 201 Created | Create new data |
| PUT | 200 OK | Update existing data |
| DELETE | 204 No Content | Delete data without returning a body |

## 7. Key Takeaways

- `status_code` explicitly defines the HTTP response status.
- `status.HTTP_200_OK` means the request was successful.
- `status.HTTP_201_CREATED` means a new resource was created.
- `status.HTTP_204_NO_CONTENT` means the request succeeded without returning a response body.
- FastAPI provides named status constants through the `status` module.
- We can use `HTTPException` when we need to return an error status, such as 404 Not Found.

### Remember

**200** – Successful request.

**201** – Successfully created.

**204** – Successfully completed, with no response body.



# FastAPI – HTTPException and Exception Handling

## 1. What is HTTPException?

FastAPI provides `HTTPException` to raise HTTP errors when something goes wrong while processing a request.

For example:
- A requested book does not exist.
- A user tries to access an unavailable resource.
- A request cannot be processed because of a specific condition.

Instead of returning an ordinary response, we can raise an HTTP exception with an appropriate status code and error message.

## 2. Importing HTTPException

```python
from fastapi import HTTPException
```

## 3. Using HTTPException

Example: Retrieving a book by ID.

```python
@app.get("/books/{book_id}")
async def get_book(book_id: int):
    for book in BOOKS:
        if book.id == book_id:
            return book

    raise HTTPException(
        status_code=404,
        detail="Book not found"
    )
```

### Explanation

- `HTTPException` – Raises an HTTP error.
- `raise` – Stops normal execution and raises the exception.
- `status_code=404` – Indicates that the requested resource was not found.
- `detail` – Provides an error message explaining the problem.

## 4. Example Response

Suppose the user requests:

```text
GET /books/100
```

If book ID 100 does not exist, FastAPI returns:

**HTTP Status Code: 404 Not Found**

Response body:

```json
{
    "detail": "Book not found"
}
```

## 5. Common HTTP Status Codes Used with HTTPException

| Status Code | Meaning | Example |
|---|---|---|
| 400 | Bad Request | Invalid request |
| 401 | Unauthorized | Authentication required |
| 403 | Forbidden | Access is not allowed |
| 404 | Not Found | Book does not exist |
| 409 | Conflict | Resource conflicts with existing data |
| 500 | Internal Server Error | Unexpected server error |

Example:

```python
raise HTTPException(
    status_code=404,
    detail="Book not found"
)
```

## 6. HTTPException vs Normal Return

### Normal response

```python
return {"message": "Book found"}
```

Returns a normal response, typically with HTTP 200 OK.

### Exception response

```python
raise HTTPException(
    status_code=404,
    detail="Book not found"
)
```

Raises an HTTP error and returns the specified status code and error details.

## 7. Important Notes

- Use `HTTPException` when an API request cannot be completed because of an error condition.
- Use `raise`, not `return`, to raise an HTTP exception.
- `status_code` specifies the HTTP status code.
- `detail` describes the error.
- FastAPI automatically converts the exception into an HTTP response.

## Key Takeaway

`HTTPException` allows us to handle errors in FastAPI by returning an appropriate HTTP status code and a meaningful error message.

In our Books API, we can use it to handle situations such as a book not being found during GET, PUT, or DELETE operations.
