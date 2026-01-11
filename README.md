# Task Management API

A complete Task Management API built with FastAPI, SQLModel, and pytest.

## Features
- Full CRUD operations for tasks
- RESTful API design
- Database persistence with SQLModel
- Comprehensive test coverage

## Tech Stack
- FastAPI: Modern, fast web framework for building APIs
- SQLModel: SQL databases in Python, with Pydantic validation
- pytest: Testing framework for Python
- uvicorn: ASGI server for serving the application

## Installation

```bash
pip install -r requirements.txt
```

## Running the Application

```bash
uvicorn src.main:app --reload
```

## Running Tests

```bash
pytest
```

## API Endpoints

- `GET /`: Health check
- `GET /health`: Health check
- `POST /tasks/`: Create a new task
- `GET /tasks/`: Get all tasks
- `GET /tasks/{id}`: Get a specific task
- `PUT /tasks/{id}`: Update a specific task
- `DELETE /tasks/{id}`: Delete a specific task