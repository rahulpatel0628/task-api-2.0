from fastapi import FastAPI
from app.api.task_api import router as task_router
from app.api.auth_api import router as auth_router
from app.models.task import Base
from app.models.user import User      
from app.database import engine

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Task API with Postgres and Login & Auth",
    version="1.1"
)


@app.get("/")
def home():
    return {
        "name": "Task API",
        "version": "1.1",
        "endpoints": [
            "/tasks",
            "/auth/register",
            "/auth/login"
        ]
    }


@app.get("/health")
def health():
    return {
        "status": "ok"
    }


app.include_router(task_router)
app.include_router(auth_router)