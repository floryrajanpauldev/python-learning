# Password Hashing – Passlib and Bcrypt

## 1. Install Packages

Install Passlib:

```bash
pip install passlib
```

Install Bcrypt version 4.0.1:

```bash
pip install bcrypt==4.0.1
```

## 2. Import CryptContext

Import `CryptContext` from Passlib:

```python
from passlib.context import CryptContext
```

## 3. What is Password Hashing?

Password hashing converts a plain-text password into a one-way hashed value before storing it in the database.

- Never store plain-text passwords.
- Store the hashed password instead.
- When a user logs in, verify the entered password against the stored hash.

**Key Takeaway:** Passlib provides password-hashing utilities, and Bcrypt is the hashing algorithm we'll use.