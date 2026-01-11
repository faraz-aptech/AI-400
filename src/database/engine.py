from sqlmodel import create_engine
from ..models.task import Task
from sqlmodel import SQLModel
from typing import Generator

# Use an in-memory SQLite database for simplicity
DATABASE_URL = "sqlite:///./task_management.db"

engine = create_engine(DATABASE_URL, echo=True)


def create_db_and_tables():
    SQLModel.metadata.create_all(engine)


def get_session() -> Generator:
    from sqlmodel import Session
    with Session(engine) as session:
        yield session