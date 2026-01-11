from fastapi import FastAPI
from .routes.task_routes import router as task_router
from .database.engine import create_db_and_tables
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create database tables on startup
    create_db_and_tables()
    yield

app = FastAPI(title="Task Management API", version="1.0.0", lifespan=lifespan)

# Include the task routes
app.include_router(task_router, prefix="/tasks", tags=["tasks"])

@app.get("/")
def read_root():
    return {"message": "Task Management API is running!"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}