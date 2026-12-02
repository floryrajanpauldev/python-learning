# Pydantic – Field Validation in FastAPI

## 1. What is Pydantic?

Pydantic is a Python library used for:

- Data modeling.
- Data parsing.
- Data validation.
- Providing detailed validation errors.

FastAPI uses Pydantic to validate incoming data before passing it to our endpoint functions.

## 2. Creating a Request Model

We create a separate request model to define the structure and validation rules for incoming data.

Example:

```python
from pydantic import BaseModel

class BookRequest(BaseModel):
    id: int
    title: str
    author: str
    description: str
    rating: int
```

### Explanation

- `BaseModel` – The base class provided by Pydantic.
- `BookRequest` – Our custom request model.
- Each attribute represents a field in the incoming data.
- Type hints define the expected data type for each field.

## 3. Field-Level Validation

Pydantic provides `Field()` to define additional validation rules for individual fields.

We can specify:

- Minimum length.
- Maximum length.
- Greater than / less than conditions.
- Greater than or equal to / less than or equal to conditions.

Example:

```python
from pydantic import BaseModel, Field

class BookRequest(BaseModel):
    id: int
    title: str = Field(min_length=3, max_length=50)
    author: str = Field(min_length=2, max_length=30)
    description: str = Field(min_length=5, max_length=100)
    rating: int = Field(ge=1, le=5)
```

## 4. Understanding Field()

| Validation | Meaning |
|---|---|
| `min_length=3` | Minimum 3 characters |
| `max_length=50` | Maximum 50 characters |
| `gt=0` | Greater than 0 |
| `lt=6` | Less than 6 |
| `ge=1` | Greater than or equal to 1 |
| `le=5` | Less than or equal to 5 |

### Example: Rating Validation

```python
rating: int = Field(ge=1, le=5)
```

This allows ratings from 1 to 5, including both 1 and 5.

- `ge` means greater than or equal to.
- `le` means less than or equal to.

## 5. Why Use Field Validation?

Suppose a user sends the following book information:

```json
{
    "id": 1,
    "title": "AB",
    "author": "James Clear",
    "description": "A book about habits",
    "rating": 8
}
```

This data violates two validation rules:

- The title has fewer than 3 characters.
- The rating is greater than 5.

Pydantic automatically identifies these validation errors.

FastAPI typically returns an HTTP `422 Unprocessable Entity` response when request data fails validation.

## 6. Important Concepts

| Concept | Purpose |
|---|---|
| `BaseModel` | Creates a Pydantic model |
| `Field()` | Defines additional field validation |
| Type hints | Define expected data types |
| `min_length` | Defines minimum string length |
| `max_length` | Defines maximum string length |
| `ge` / `le` | Defines inclusive numeric boundaries |
| `gt` / `lt` | Defines exclusive numeric boundaries |

## Key Takeaway

Pydantic allows us to create request models and validate incoming data before processing it in our FastAPI endpoints.

`BaseModel` defines the model, while `Field()` lets us specify additional validation conditions for each field.

# Converting Pydantic Request into a Book Object

## 1. Why Do We Convert the Request?

In our FastAPI application, incoming data is received and validated using a Pydantic request model.

After validation, we convert the request data into a `Book` object and add it to our `BOOKS` list.

We use two different classes:

- `BookRequest` – Validates incoming data.
- `Book` – Represents the actual book object in our application.

## 2. Pydantic Request Model

```python
from pydantic import BaseModel, Field

class BookRequest(BaseModel):
    id: int
    title: str = Field(min_length=3, max_length=50)
    author: str = Field(min_length=2, max_length=30)
    description: str = Field(min_length=5, max_length=100)
    rating: int = Field(ge=1, le=5)
```

The `BookRequest` model validates the incoming data based on the defined types and field rules.

## 3. Book Class

```python
class Book:
    def __init__(self, id, title, author, description, rating):
        self.id = id
        self.title = title
        self.author = author
        self.description = description
        self.rating = rating
```

The `Book` class represents a book object with its attributes.

## 4. Converting the Request into a Book Object

We can use `model_dump()` and the dictionary unpacking operator (`**`) to convert the validated Pydantic request into a `Book` object.

```python
@app.post("/books/create_book")
async def create_book(new_book: BookRequest):
    book = Book(**new_book.model_dump())
    BOOKS.append(book)
```

### Explanation

**Step 1: Receive the request**

```python
new_book: BookRequest
```

FastAPI receives the incoming JSON data and validates it using the `BookRequest` model.

**Step 2: Convert the Pydantic model into a dictionary**

```python
new_book.model_dump()
```

`model_dump()` converts the Pydantic model into a Python dictionary.

Example:

```python
{
    "id": 6,
    "title": "Python for Beginners",
    "author": "David Brown",
    "description": "A beginner-friendly Python book",
    "rating": 5
}
```

**Step 3: Create a Book object**

```python
Book(**new_book.model_dump())
```

The `**` operator unpacks the dictionary into keyword arguments.

It is equivalent to:

```python
Book(
    id=6,
    title="Python for Beginners",
    author="David Brown",
    description="A beginner-friendly Python book",
    rating=5
)
```

**Step 4: Add the book to the list**

```python
BOOKS.append(book)
```

The newly created Book object is added to the `BOOKS` list.

## 5. Understanding the Data Flow

1. Frontend sends JSON data.
2. FastAPI receives the request.
3. Pydantic validates the incoming data.
4. `model_dump()` converts the request model into a dictionary.
5. `**` unpacks the dictionary.
6. `Book()` creates a Book object.
7. `append()` adds the object to the `BOOKS` list.

## 6. Important Concepts

| Concept | Purpose |
|---|---|
| `BookRequest` | Validates incoming request data |
| `BaseModel` | Base class for Pydantic models |
| `model_dump()` | Converts a Pydantic model into a dictionary |
| `**` | Unpacks dictionary key-value pairs into keyword arguments |
| `Book()` | Creates a Book object |
| `append()` | Adds the object to a Python list |

## Key Takeaway

Pydantic validates incoming data, `model_dump()` converts the validated model into a dictionary, and `**` unpacks the dictionary to create a `Book` object.

This separates request validation from the application's own data objects.
