# FastAPI – Path Parameters

## 1. What Are Path Parameters?

Path parameters are values attached to a URL path that allow us to identify a specific resource.

They are commonly used to retrieve information based on its location or identifier.

### Real-world example

Think about a computer file system:

```text
Documents/
    Projects/
        project1/
            README.md
```

The path helps us identify the specific file or resource we want to access.

Similarly, in an API, path parameters help identify a particular resource.

## 2. Static Path Parameters

A static path is a fixed URL.

Example:

```python
@app.get("/books")
async def get_books():
    return {"message": "List of all books"}
```

Request URL:

```text
http://127.0.0.1:8000/books
```

The `/books` path is static because it does not change.

## 3. Dynamic Path Parameters

Instead of creating a separate endpoint for every book, we can use a dynamic path parameter.

For example:

```text
http://127.0.0.1:8000/books/book_one
http://127.0.0.1:8000/books/book_two
http://127.0.0.1:8000/books/book_three
```

We can handle all these requests using one endpoint.

### Example

```python
@app.get("/books/{dynamic_param}")
async def get_books(dynamic_param):
    return {"dynamic_param": dynamic_param}
```

### Understanding the code

**`@app.get("/books/{dynamic_param}")`**

- Defines a GET endpoint.
- `{dynamic_param}` represents a dynamic path parameter.
- The value inside the curly braces is supplied through the URL.

**`async def get_books(dynamic_param):`**

- The function receives the path parameter.
- The parameter name in the function matches the name inside the URL.

**`return {"dynamic_param": dynamic_param}`**

- Returns the value received from the URL.
- FastAPI converts the returned dictionary into JSON.

## 4. Request and Response

When we send this request:

```text
GET http://127.0.0.1:8000/books/book_one
```

FastAPI extracts `book_one` from the URL and passes it to the function.

Expected response:

```json
{
    "dynamic_param": "book_one"
}
```

Another request:

```text
GET http://127.0.0.1:8000/books/book_two
```

Expected response:

```json
{
    "dynamic_param": "book_two"
}
```

The same endpoint handles different values.

## 5. Order Matters in Path Parameters

The order in which we define API routes matters, especially when static and dynamic paths could match the same URL.

For example:

```python
@app.get("/books/{book_name}")
async def get_book(book_name: str):
    return {"book_name": book_name}

@app.get("/books/latest")
async def get_latest_book():
    return {"message": "Latest book"}
```

Here, `/books/latest` may match the dynamic route first, treating `latest` as the `book_name`.

To avoid this, define the more specific static route first:

```python
@app.get("/books/latest")
async def get_latest_book():
    return {"message": "Latest book"}

@app.get("/books/{book_name}")
async def get_book(book_name: str):
    return {"book_name": book_name}
```
http://127.0.0.1:8000/books/World%20History
the url will have %20 which is space
## 6. Key Takeaways

- Static paths have fixed URL values, such as `/books`.
- Dynamic paths accept values through the URL, such as `/books/book_one`.
- Curly braces `{}` define a path parameter.
- The function parameter name must match the path parameter name.
- FastAPI extracts the value from the URL and passes it to the function.
- Route order matters when static and dynamic paths could match the same URL.