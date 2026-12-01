# FastAPI – Query Parameters

## 1. What Are Query Parameters?

Query parameters are request parameters attached to a URL after a question mark (`?`).

They are used to pass additional information to an API, commonly for filtering, searching, sorting, and pagination.

Query parameters use **name=value** pairs.

### Example

```text
http://127.0.0.1:8000/books/?category=science
```

Here:

- `/books/` is the URL path.
- `?` indicates the beginning of the query parameters.
- `category` is the parameter name.
- `science` is the parameter value.

## 2. Creating an Endpoint Using Query Parameters

```python
@app.get("/books/")
async def get_books_by_query(category: str):
    books_to_return = []

    for book in Books:
        if book.get("category").casefold() == category.casefold():
            books_to_return.append(book)

    return books_to_return
```

### Understanding the code

**`@app.get("/books/")`**

Defines a GET endpoint with the path `/books/`.

**`category: str`**

- Defines a query parameter named `category`.
- `str` indicates that the parameter is expected to be a string.
- FastAPI automatically extracts the value from the URL.

**`books_to_return = []`**

Creates an empty list to store books matching the requested category.

**`for book in Books:`**

Loops through the existing list of books.

**`book.get("category").casefold() == category.casefold()`**

- Retrieves the category of each book.
- `casefold()` makes the comparison case-insensitive.
- For example, `Science`, `SCIENCE`, and `science` will match.

**`books_to_return.append(book)`**

Adds matching books to the result list.

**`return books_to_return`**

Returns all books matching the requested category.

## 3. Request and Response

Request:

```text
GET http://127.0.0.1:8000/books/?category=science
```

Expected response:

```json
[
    {
        "title": "Introduction to Physics",
        "author": "John Smith",
        "category": "Science"
    }
]
```

Only books belonging to the Science category are returned.

## 4. Using Multiple Query Parameters

We can pass multiple query parameters using `&`.

Example:

```text
http://127.0.0.1:8000/books/?category=science&author=John%20Smith
```

Here:
- `category=science`
- `author=John Smith`

We can define both parameters in our function:

```python
@app.get("/books/")
async def get_books(category: str, author: str):
    # Filter books using category and author
    pass
```

## 5. Combining Path Parameters and Query Parameters

We can use path parameters and query parameters together in the same endpoint.

Example:

```text
http://127.0.0.1:8000/books/author/?category=science
```

Here:

- `/books/author/` is the path.
- `category=science` is the query parameter.

Example implementation:

```python
@app.get("/books/{author}/")
async def get_books_by_author(author: str, category: str):
    # Filter books by author and category
    pass
```

In this example:
- `author` is a path parameter.
- `category` is a query parameter.

## 6. Path Parameters vs Query Parameters

| Path Parameters | Query Parameters |
|---|---|
| Attached to the URL path | Attached after `?` |
| Identify a specific resource | Often filter or customize results |
| Use `{}` in FastAPI routes | Declared as function parameters |
| Example: `/books/1` | Example: `/books/?category=science` |

## 7. Key Takeaways

- Query parameters are added after `?`.
- They use name=value pairs.
- Multiple query parameters are separated by `&`.
- FastAPI automatically extracts query parameter values.
- Query parameters are commonly used for filtering and searching.
- Path parameters and query parameters can be used together.