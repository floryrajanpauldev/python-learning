# add all reusable code here
from sqlalchemy import StaticPool, create_engine
from sqlalchemy.orm import sessionmaker
from database import Base
from models import Users, Todos
from routers.auth import bcrypt_context
import pytest


SQLALCHEMY_DATABASE_URL = "sqlite:///./testdb.db"  # Use a file-based SQLite database for testing in fastapi path

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, 
    connect_args={"check_same_thread": False},
    poolclass=StaticPool  # Use StaticPool for SQLite to allow multiple connections in tests
)

TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base.metadata.create_all(bind=engine)  # Create the database tables based on the models for testing

def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()

def override_get_current_user():
    return Users(id=1, username="flodos", role="admin")


@pytest.fixture(autouse=True)
def reset_test_database():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def test_user():
    db = TestingSessionLocal()
    try:
        user = Users(
            username="testuser",
            email="testuser@example.com",
            first_name="Test",
            last_name="User",
            hashed_password=bcrypt_context.hash("old-password"),
            role="user",
            phone_number="555-0100",
        )
        db.add(user)
        db.commit()
        db.refresh(user)
        return user.id
    finally:
        db.close()


@pytest.fixture
def test_todo():
    todo = Todos(
        id=1,
        title="Test Todo",
        description="This is a test todo",
        priority=1,
        complete=False,
        owner_id=1
    )

    db = TestingSessionLocal()
    try:
        db.add(todo)
        db.commit()
        db.refresh(todo)
        yield todo
    finally:
        if todo.id is not None:
            db.query(Todos).filter(Todos.id == todo.id).delete(synchronize_session=False)
            db.commit()
        db.close()
