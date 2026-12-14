from fastapi import status
from fastapi.testclient import TestClient
from main import app
from models import Users
from routers.auth import bcrypt_context, get_current_user
from routers.users import get_db
from utils import (
    TestingSessionLocal,
    override_get_current_user,
    override_get_db,
    reset_test_database,
    test_user,
)

app.dependency_overrides[get_db] = override_get_db
app.dependency_overrides[get_current_user] = override_get_current_user

client = TestClient(app)


def test_read_all_users(test_user):
    response = client.get("/users/users")

    assert response.status_code == status.HTTP_200_OK
    users = response.json()
    assert len(users) == 1
    assert users[0]["id"] == test_user
    assert users[0]["username"] == "testuser"
    assert users[0]["email"] == "testuser@example.com"


def test_read_all_users_requires_admin(monkeypatch):
    non_admin = Users(id=2, username="member", role="user")
    monkeypatch.setitem(app.dependency_overrides, get_current_user, lambda: non_admin)

    response = client.get("/users/users")

    assert response.status_code == status.HTTP_403_FORBIDDEN
    assert response.json() == {"detail": "Insufficient permissions"}


def test_change_user_password(test_user):
    response = client.put(
        f"/users/{test_user}/password",
        json={"password": "old-password", "new_password": "new-password"},
    )

    assert response.status_code == status.HTTP_200_OK
    assert response.json() == {"detail": "Password updated successfully"}

    db = TestingSessionLocal()
    try:
        user = db.query(Users).filter(Users.id == test_user).first()
        assert user is not None
        assert bcrypt_context.verify("new-password", user.hashed_password)
    finally:
        db.close()


def test_change_user_password_rejects_incorrect_current_password(test_user):
    response = client.put(
        f"/users/{test_user}/password",
        json={"password": "wrong-password", "new_password": "new-password"},
    )

    assert response.status_code == status.HTTP_400_BAD_REQUEST
    assert response.json() == {"detail": "Current password is incorrect"}


def test_change_password_for_missing_user_returns_not_found():
    response = client.put(
        "/users/999/password",
        json={"password": "old-password", "new_password": "new-password"},
    )

    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json() == {"detail": "User not found"}


def test_change_user_phone_number(test_user):
    response = client.put(
        f"/users/phonenumber/{test_user}",
        json={"phone_number": "555-0101"},
    )

    assert response.status_code == status.HTTP_204_NO_CONTENT
    assert response.content == b""

    db = TestingSessionLocal()
    try:
        user = db.query(Users).filter(Users.id == test_user).first()
        assert user is not None
        assert user.phone_number == "555-0101"
    finally:
        db.close()


def test_change_phone_number_for_missing_user_returns_not_found():
    response = client.put(
        "/users/phonenumber/999",
        json={"phone_number": "555-0101"},
    )

    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json() == {"detail": "User not found"}