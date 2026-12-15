from datetime import timedelta

import pytest
from fastapi import status
from fastapi.testclient import TestClient
from jose import jwt
from main import app
from models import Users
from routers.auth import (
    ALGORITHM,
    SECRET_KEY,
    bcrypt_context,
    create_access_token,
    get_current_user,
    get_db,
)
from utils import TestingSessionLocal, override_get_db, reset_test_database, test_user

app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)


def test_login_page_renders_template():
    response = client.get("/auth/login-page")

    assert response.status_code == status.HTTP_200_OK
    assert "Login" in response.text
    assert "/static/css/base.css" in response.text


def test_create_user():
    user_data = {
        "username": "newuser",
        "email": "newuser@example.com",
        "first_name": "New",
        "last_name": "User",
        "password": "new-password",
        "role": "user",
    }

    response = client.post("/auth/", json=user_data)

    assert response.status_code == status.HTTP_201_CREATED
    assert response.json() == {
        "id": 1,
        "username": user_data["username"],
        "email": user_data["email"],
        "first_name": user_data["first_name"],
        "last_name": user_data["last_name"],
        "is_active": True,
        "role": user_data["role"],
        "phone_number": None,
    }

    db = TestingSessionLocal()
    try:
        user = db.query(Users).filter(Users.id == response.json()["id"]).first()
        assert user is not None
        assert user.hashed_password != user_data["password"]
        assert bcrypt_context.verify(user_data["password"], user.hashed_password)
    finally:
        db.close()


@pytest.mark.parametrize(
    ("username", "email"),
    [
        ("testuser", "other@example.com"),
        ("otheruser", "testuser@example.com"),
    ],
)
def test_create_user_rejects_duplicate_username_or_email(
    test_user, username, email
):
    response = client.post(
        "/auth/",
        json={
            "username": username,
            "email": email,
            "first_name": "Another",
            "last_name": "User",
            "password": "new-password",
            "role": "user",
        },
    )

    assert response.status_code == status.HTTP_409_CONFLICT
    assert response.json() == {
        "detail": "Username or email is already registered"
    }


def test_login_returns_access_token(test_user):
    response = client.post(
        "/auth/token",
        data={"username": "testuser", "password": "old-password"},
    )

    assert response.status_code == status.HTTP_200_OK
    token_data = response.json()
    assert token_data["token_type"] == "bearer"

    claims = jwt.decode(token_data["access_token"], SECRET_KEY, algorithms=[ALGORITHM])
    assert claims["sub"] == "testuser"
    assert claims["user_id"] == test_user
    assert claims["role"] == "user"


@pytest.mark.asyncio
async def test_get_current_user_valid_token(test_user):
    db = TestingSessionLocal()
    try:
        user = db.query(Users).filter(Users.id == test_user).first()
        assert user is not None
        token = create_access_token(
            user.username,
            user.id,
            user.role,
            timedelta(minutes=5),
        )

        current_user = await get_current_user(token, db)

        assert current_user.id == test_user
        assert current_user.username == "testuser"
    finally:
        db.close()


@pytest.mark.parametrize(
    ("username", "password"),
    [
        ("missing-user", "old-password"),
        ("testuser", "wrong-password"),
    ],
)
def test_login_rejects_invalid_credentials(test_user, username, password):
    response = client.post(
        "/auth/token",
        data={"username": username, "password": password},
    )

    assert response.status_code == status.HTTP_401_UNAUTHORIZED
    assert response.json() == {"detail": "Invalid username or password"}