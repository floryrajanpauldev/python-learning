# FastAPI – Overview and Setup

## 1. What is FastAPI?

**FastAPI** is a modern, high-performance Python web framework used to build APIs, especially RESTful APIs.

It allows developers to build APIs quickly with less boilerplate code, built-in data validation, and automatic interactive documentation.

Official documentation: https://fastapi.tiangolo.com/

## 2. Key Features of FastAPI

- **Fast Performance:** Built for high performance and asynchronous programming.
- **Fast Development:** Helps developers build APIs with less code.
- **Data Validation:** Uses Python type hints and Pydantic to validate request data.
- **Easy to Learn:** Has a simple and developer-friendly syntax.
- **Robust:** Suitable for building production-ready applications.
- **Automatic Documentation:** Generates interactive API documentation automatically.
- **Open Standards:** Supports OpenAPI and JSON Schema standards.

## 3. Where Does FastAPI Fit in Application Architecture?

FastAPI acts as the backend layer between the frontend application and the data source.

### Example architecture

```text
Frontend (React Application)
          |
          | HTTP Request (GET, POST, PUT, DELETE)
          v
     FastAPI Server
          |
          v
    Business Logic
          |
          v
       Database
```

### Responsibilities

**Frontend (React):**
- Displays the user interface.
- Sends HTTP requests to the backend.
- Displays data received from the API.

**FastAPI Backend:**
- Receives API requests.
- Validates incoming data.
- Executes business logic.
- Communicates with the database.
- Returns responses, usually in JSON format.

**Database:**
- Stores and retrieves application data.

## 4. What Can We Build with FastAPI?

- RESTful APIs
- Backend services for React applications
- Full-stack web applications
- Microservices
- AI and machine learning application backends
- Internet of Things (IoT) application backends

FastAPI can provide an independent backend service that communicates with other applications through APIs.

## 5. Virtual Environments in Python

A **virtual environment** is an isolated Python environment that allows a project to have its own dependencies.

Different projects may require different versions of the same Python package.

For example:

- Project A may use FastAPI version 1.
- Project B may use a different FastAPI version.

Virtual environments prevent dependencies from different projects from interfering with one another.

### Why use virtual environments?

- Keeps project dependencies isolated.
- Prevents version conflicts.
- Makes projects easier to maintain.
- Helps reproduce the same development environment.

## 6. Installing Dependencies Using pip

**pip** is Python's package installer. It is used to install and manage Python packages.

Check whether pip is installed:

```bash
python3 -m pip --version
```

List installed packages:

```bash
python3 -m pip list
```

Use `python3 -m pip` rather than `pip 3`; to list packages in an activated virtual environment, use `python -m pip list`.

## 7. Setting Up a FastAPI Project on macOS

### Step 1: Create a project folder

```bash
mkdir FastAPI
cd FastAPI
```

### Step 2: Create a virtual environment

```bash
python3 -m venv .venv
```

Here:
- `python3` runs Python.
- `-m venv` runs Python's virtual environment module.
- `.venv` or `fastapienv` is the name of the environment folder.

### Step 3: Activate the virtual environment

```bash
source .venv/bin/activate
source fastapienv/bin/activate
```

After activation, you should see `(.venv)` or `fastapi` in your terminal.

### Step 4: Install FastAPI

```bash
python -m pip install "fastapi[standard]"
```

This installs FastAPI and the standard set of recommended dependencies, including the development server tooling.

### Step 5: Verify installation

```bash
python -m pip show fastapi
```

### Step 6: Deactivate the virtual environment

When finished working:

```bash
deactivate
```

## 8. Important Commands

| Command | Purpose |
|---|---|
| `python3 -m pip --version` | Check pip version |
| `python3 -m pip list` | List installed packages |
| `python3 -m venv fastapienv` | Create virtual environment |
| `source fastapienv/bin/activate` | Activate environment on macOS |
| `python -m pip install "fastapi[standard]"` | Install FastAPI  - Builds the API|
| `python -m pip show fastapi` | Check FastAPI installation |
| `python -m pip install "uvicorn[standard]"` | The ASGI server.  Runs the API server|
| `uvicorn books:app --reload` | books is filename, Runs the fastapi app |
| `deactivate` | Deactivate environment |
| `fastapi run books.py` |This will start the production mode of fastapi cli |
| `fastapi dev books.py` |This will start the development mode of fastapi cli |

## Run the file
`cd fastapi/02-project1-books`
`source fastapienv/bin/activate`
`python3 -m uvicorn books:app --reload`

## 9. Key Takeaways

- FastAPI is a Python web framework for building APIs.
- It supports data validation, asynchronous programming, and automatic API documentation.
- It follows OpenAPI and JSON Schema standards.
- FastAPI commonly acts as the backend between a React frontend and a database.
- A virtual environment isolates project dependencies.
- pip is used to install Python packages.


#Swagger will allow us to see all the api endpoints
http://127.0.0.1:8000/docs