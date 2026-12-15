from datetime import timedelta

from fastapi.testclient import TestClient
from pytest import main
from main import app
from fastapi import status
from routers.auth import create_access_token, get_db
from utils import override_get_db, reset_test_database, test_user

app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)


def test_home_redirects_to_login_without_token():
    response = client.get("/", follow_redirects=False)

    assert response.status_code == status.HTTP_303_SEE_OTHER
    assert response.headers["location"] == "/auth/login-page"


def test_home_redirects_authenticated_user_to_todos(test_user):
    token = create_access_token(
        "testuser",
        test_user,
        "user",
        timedelta(minutes=5),
    )
    response = client.get(
        "/",
        headers={"Cookie": f"access_token={token}"},
        follow_redirects=False,
    )

    assert response.status_code == status.HTTP_303_SEE_OTHER
    assert response.headers["location"] == "/todos/todo-page"


def test_home_redirects_invalid_token_to_login():
    response = client.get(
        "/",
        headers={"Cookie": "access_token=invalid-token"},
        follow_redirects=False,
    )

    assert response.status_code == status.HTTP_303_SEE_OTHER
    assert response.headers["location"] == "/auth/login-page"
    assert "access_token" in response.headers["set-cookie"]


def test_static_css_is_served():
    response = client.get("/static/css/base.css")

    assert response.status_code == status.HTTP_200_OK
    assert "color: red" in response.text


def test_return_health_check():
    response = client.get("/health")
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == {"status": "Healthy"}
