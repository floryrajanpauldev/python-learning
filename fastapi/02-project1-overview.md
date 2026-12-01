# FastAPI – First Project: Books API

## 1. Project Overview

We will build a simple **Books API** using FastAPI.

The application will allow users to manage a collection of books by performing CRUD operations.

Each book will have the following properties:

- **Title:** Name of the book
- **Author:** Name of the author
- **Category:** Category of the book (Science, History, Mathematics)

Example:

```json
{
    "title": "Introduction to Physics",
    "author": "John Smith",
    "category": "Science"
}
```

## 2. What Will We Learn?

Through this project, we will learn:

- How to create a FastAPI application.
- How to create API endpoints.
- How to handle HTTP requests and responses.
- How to perform CRUD operations.
- How to use Swagger UI for API documentation.
- How to read, create, update, and delete books.

## 3. What Is CRUD?

CRUD represents the four basic operations used to manage application data.

| Operation | Meaning | HTTP Method |
|---|---|---|
| Create | Add a new book | POST |
| Read | Retrieve books | GET |
| Update | Modify an existing book | PUT |
| Delete | Remove a book | DELETE |

## 4. How Does the Frontend Communicate with FastAPI?

The frontend sends an HTTP request to the FastAPI backend. FastAPI processes the request and sends an HTTP response back.

```text
       Frontend (Webpage)
                |
                | HTTP Request
                | GET / POST / PUT / DELETE
                v
          FastAPI Server
                |
                | Process Request
                | Execute Business Logic
                v
          HTTP Response
                |
                | JSON Data / Status
                v
       Frontend (Webpage)
```

## 5. HTTP Request Methods

### GET – Read

Retrieves existing information from the API.

Example: Get the list of all books.

### POST – Create

Creates a new resource.

Example: Add a new book.

### PUT – Update

Updates an existing resource.

Example: Change a book's title or author.

### DELETE – Delete

Deletes an existing resource.

Example: Remove a book from the collection.

## 6. Swagger UI

FastAPI automatically generates interactive API documentation using OpenAPI.

Swagger UI allows developers to:

- View available API endpoints.
- See the supported HTTP methods.
- Provide input data for requests.
- Execute API requests directly from the browser.
- View the API responses.

Once the application is running, Swagger UI is usually available at:

```text
http://127.0.0.1:8000/docs
```

## 7. First Operation: GET Request

We will begin with the **GET request**.

The goal is to retrieve and display the list of books.

Example endpoint:

```text
GET /books
```

Expected response:

```json
[
    {
        "title": "Introduction to Physics",
        "author": "John Smith",
        "category": "Science"
    },
    {
        "title": "World History",
        "author": "David Brown",
        "category": "History"
    }
]
```

This is our first step toward building a complete Books API.