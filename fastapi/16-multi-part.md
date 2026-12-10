# FastAPI – python-multipart

## 1. Install Package

```bash
pip install python-multipart
```

## 2. What is python-multipart?

`python-multipart` is a library used by FastAPI to handle form data submitted through HTTP requests.

It is commonly used when:
- Submitting login forms.
- Submitting username and password fields.
- Handling form data using `Form()`.

## 3. Example

```python
from fastapi import Form

@app.post("/login")
async def login(
    username: str = Form(),
    password: str = Form()
):
    return {
        "username": username,
        "password": password
    }
```

**Key Takeaway:** FastAPI uses `python-multipart` to parse form submissions. It is required when using `Form()`.