# FastAPI – Encode and Decode JWT

## 1. Install python-jose

```bash
pip install "python-jose[cryptography]"
```

## 2. Import JWT

```python
from jose import jwt
```

## 3. Generate a Secret Key

Run this command in Terminal:

```bash
openssl rand -hex 32
```

This generates a random 32-byte secret key.

Store the generated key securely on the server.

## 4. Define JWT Configuration

```python
SECRET_KEY = "your_generated_secret_key"
ALGORITHM = "HS256"
```

- `SECRET_KEY` – Used to sign and verify the token.
- `ALGORITHM` – Algorithm used to sign the JWT.

## 5. Encode JWT (Create Token)

Use `jwt.encode()` to create a JWT.

```python
from jose import jwt

data = {
    "sub": "1",
    "username": "john"
}

token = jwt.encode(data, SECRET_KEY, algorithm=ALGORITHM)

print(token)
```

The `sub` claim identifies the subject (in our example, user ID 1).

## 6. Decode JWT (Read and Verify Token)

Use `jwt.decode()` to decode and verify a JWT.

```python
payload = jwt.decode(
    token,
    SECRET_KEY,
    algorithms=[ALGORITHM]
)

print(payload)
```

The decoded payload will look like:

```python
{
    "sub": "1",
    "username": "john"
}
```

`jwt.decode()` verifies the signature and validates registered claims such as expiration (`exp`) if present.

## Key Takeaways

| Method | Purpose |
|---|---|
| `jwt.encode()` | Creates and signs a JWT |
| `jwt.decode()` | Verifies the JWT and returns its payload |
| `SECRET_KEY` | Secret used to sign and verify tokens |
| `ALGORITHM` | Signing algorithm, such as HS256 |

**Important:** Never expose your secret key or store sensitive information such as passwords in the JWT payload. Use an expiration claim (`exp`) to limit token validity.