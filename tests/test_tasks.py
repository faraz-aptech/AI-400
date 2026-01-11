import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel, create_engine
from sqlmodel.pool import StaticPool
from src.main import app
from src.database.engine import get_session
from src.models.task import Task


@pytest.fixture(name="session")
def session_fixture():
    engine = create_engine(
        "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
    )
    SQLModel.metadata.create_all(engine)
    with Session(engine) as session:
        yield session


@pytest.fixture(name="client")
def client_fixture(session: Session):
    def get_session_override():
        return session

    app.dependency_overrides[get_session] = get_session_override
    client = TestClient(app)
    yield client
    app.dependency_overrides.clear()


def test_create_task(client: TestClient):
    response = client.post("/tasks/", json={
        "title": "Test Task",
        "description": "Test Description",
        "completed": False
    })
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Test Task"
    assert data["description"] == "Test Description"
    assert data["completed"] is False
    assert "id" in data


def test_read_task(client: TestClient, session: Session):
    # First create a task
    task = Task(title="Test Task", description="Test Description", completed=False)
    session.add(task)
    session.commit()
    session.refresh(task)

    response = client.get(f"/tasks/{task.id}")
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Test Task"
    assert data["description"] == "Test Description"


def test_read_tasks(client: TestClient, session: Session):
    # Create multiple tasks
    task1 = Task(title="Task 1", description="Description 1", completed=False)
    task2 = Task(title="Task 2", description="Description 2", completed=True)
    session.add(task1)
    session.add(task2)
    session.commit()

    response = client.get("/tasks/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 2


def test_update_task(client: TestClient, session: Session):
    # Create a task
    task = Task(title="Original Task", description="Original Description", completed=False)
    session.add(task)
    session.commit()
    session.refresh(task)

    # Update the task
    response = client.put(f"/tasks/{task.id}", json={
        "title": "Updated Task",
        "description": "Updated Description",
        "completed": True
    })
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Updated Task"
    assert data["completed"] is True


def test_delete_task(client: TestClient, session: Session):
    # Create a task
    task = Task(title="Task to Delete", description="Description", completed=False)
    session.add(task)
    session.commit()
    session.refresh(task)

    # Delete the task
    response = client.delete(f"/tasks/{task.id}")
    assert response.status_code == 200

    # Verify the task is deleted
    response = client.get(f"/tasks/{task.id}")
    assert response.status_code == 404