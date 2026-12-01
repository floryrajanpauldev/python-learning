# FastAPI – Creating a FastAPI Application

## 1. Import FastAPI

To create a FastAPI application, we first import the `FastAPI` class from the `fastapi` package.

```python
from fastapi import FastAPI
```

- `fastapi` is the Python package.
- `FastAPI` is the class provided by the package.
- We import this class to create our application.

## 2. Create a FastAPI Application

```python
app = FastAPI()
```

- `FastAPI()` creates an instance of the FastAPI class.
- `app` is the variable that holds the application instance.
- We use `app` to define API endpoints and configure our application.

## 3. Complete Code

Inside `books.py`:

```python
from fastapi import FastAPI

app = FastAPI()
```

## 4. Understanding the Code

| Code | Explanation |
|---|---|
| `from fastapi import FastAPI` | Imports the FastAPI class |
| `FastAPI()` | Creates a FastAPI application instance |
| `app` | Holds the application instance |

## Key Takeaway

The `app` instance is the starting point of our FastAPI application. We will use it to create endpoints for our Books API, starting with a GET request.

# FastAPI – Creating a GET Endpoint

## 1. What is an API Endpoint?

An API endpoint is a URL through which a client (such as a React application or webpage) communicates with the backend.

In FastAPI, we use decorators to define API endpoints.

## 2. Creating a GET Endpoint

```python
@app.get("/api-endpoint")
async def first_api():
    return {"message": "Hello Eric!"}
```

## 3. Understanding the Code

### `@app.get("/api-endpoint")`

- `@app.get()` is a FastAPI decorator.
- It defines an endpoint that handles HTTP GET requests.
- `/api-endpoint` is the URL path for this endpoint.

### `async def first_api():`

- Defines an asynchronous Python function.
- `first_api` is the function name.
- FastAPI executes this function when a GET request reaches the endpoint.
- `async` allows the function to use asynchronous operations with `await`.

### `return`

```python
return {"message": "Hello Eric!"}
```

- Returns a Python dictionary.
- FastAPI automatically converts the dictionary into a JSON response.

## 4. Expected API Response

When a client sends a GET request to `/api-endpoint`, the response will be:

```json
{
    "message": "Hello Eric!"
}
```

## 5. Key Takeaways

- `@app.get()` creates a GET endpoint.
- The URL path identifies the endpoint.
- The function contains the logic executed when the endpoint is called.
- `return` sends the response back to the client.
- FastAPI automatically converts Python dictionaries into JSON responses.