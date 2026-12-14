from fastapi import status
from fastapi.testclient import TestClient
from main import app
from routers.auth import get_current_user
from routers.todos import get_db
from utils import (
    TestingSessionLocal,
    Todos,
    override_get_current_user,
    override_get_db,
    reset_test_database,
    test_todo,
)

app.dependency_overrides[get_db] = override_get_db
app.dependency_overrides[get_current_user] = override_get_current_user

client = TestClient(app)


def test_read_todos(test_todo):
    response = client.get("/todos")
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == [{
        "id": test_todo.id,
        "title": test_todo.title,
        "description": test_todo.description,
        "priority": test_todo.priority,
        "complete": test_todo.complete,
        "owner_id": test_todo.owner_id,
    }]

def test_read_todo_by_id(test_todo):
    response = client.get(f"/todos/{test_todo.id}")
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == {
        "id": test_todo.id,
        "title": test_todo.title,
        "description": test_todo.description,
        "priority": test_todo.priority,
        "complete": test_todo.complete,
        "owner_id": test_todo.owner_id,
    }

def test_read_todo_not_found():
    response = client.get("/todos/999")
    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json() == {"detail": "Todo not found"}  

def test_create_todo():
    todo_data = {
        "title": "New Todo",
        "description": "This is a new todo",
        "priority": 2,
        "complete": False
    }
    response = client.post("/todos", json=todo_data)
    assert response.status_code == status.HTTP_201_CREATED
    db = TestingSessionLocal()
    try:
        model = db.query(Todos).filter(Todos.id == response.json()["id"]).first()
        assert model is not None
        assert model.title == todo_data["title"]
        assert model.description == todo_data["description"]
        assert model.priority == todo_data["priority"]
        assert model.complete == todo_data["complete"]
        assert model.owner_id == 1
    finally:
        db.close()

def test_update_todo(test_todo):
    request_data = {
        "title": "Change the title of the todo already saved",
        "description": "This is the updated description",
        "priority": 3,
        "complete": True,
    }

    response = client.put(f"/todos/{test_todo.id}", json=request_data)

    assert response.status_code == status.HTTP_200_OK

    db = TestingSessionLocal()
    try:
        model = db.query(Todos).filter(Todos.id == test_todo.id).first()
        assert model is not None
        assert model.title == request_data["title"]
        assert model.description == request_data["description"]
        assert model.priority == request_data["priority"]
        assert model.complete == request_data["complete"]
    finally:
        db.close()

def test_delete_todo(test_todo):
    response = client.delete("/todos/1")
    assert response.status_code == status.HTTP_204_NO_CONTENT
    db = TestingSessionLocal()
    try:
        model = db.query(Todos).filter(Todos.id == 1).first()
        assert model is None
    finally:
        db.close()

def test_delete_todo_not_found(test_todo):
    response = client.delete(f"/todos/999")
    assert response.status_code == 404
    assert response.json() == {'detail': 'Todo not found'}