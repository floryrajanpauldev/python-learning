# DELETE Request in FastAPI

## 1. What is a DELETE Request?

A **DELETE request** is used to remove an existing resource from the server.

For example, in our Books API, we use DELETE to remove a book from the `BOOKS` list.

## 2. DELETE Endpoint

Example URL:

```text
http://127.0.0.1:8000/books/delete_book/{book_title}
```

Here, `book_title` is a **path parameter** that identifies which book we want to delete.

## 3. Using DELETE in FastAPI

```python
@app.delete("/books/delete_book/{book_title}")
async def delete_book(book_title: str):
    pass
```

### Explanation

- `@app.delete()` – Defines an endpoint that accepts DELETE requests.
- `book_title` – Receives the book title from the URL.
- The backend searches for the matching book.
- The matching book is removed from the `BOOKS` list.

## 4. Using Python's pop() Method

Python provides the `pop()` method to remove an item from a list using its index.

Example:

```python
books = ["Python", "Java", "React"]

books.pop(1)

print(books)
```

Output:

```text
['Python', 'React']
```

Here:
- `pop(1)` removes the item at index `1`.
- Python list indexes start at `0`.
- `pop()` also returns the item that was removed.

### Using pop() in our Books API

We can first find the index of the book we want to delete and then use `pop()` to remove it.

```python
for index, book in enumerate(BOOKS):
    if book.get("title").casefold() == book_title.casefold():
        BOOKS.pop(index)
        break
```

### Explanation

- `enumerate(BOOKS)` – Gives us both the index and the book.
- `index` – Stores the position of the book in the list.
- `book` – Represents the current book dictionary.
- `.casefold()` – Compares titles without case sensitivity.
- `BOOKS.pop(index)` – Removes the matching book.
- `break` – Stops the loop once the book is found and deleted.

## 5. HTTP Methods Summary

| HTTP Method | Purpose | FastAPI Decorator |
|---|---|---|
| GET | Retrieve data | `@app.get()` |
| POST | Create data | `@app.post()` |
| PUT | Update data | `@app.put()` |
| DELETE | Delete data | `@app.delete()` |

## Key Takeaway

**DELETE** removes an existing resource from the server.

Python's `pop()` method removes an item from a list using its index and returns the removed item.

In our Books API, we use `enumerate()` to find the book's index and `pop()` to remove it.


** Small note: If the book title does not exist, the loop simply finishes without deleting anything. In a more complete API, we would return a 404 Not Found response.