from fastapi import FastAPI
from app.api.task_api import router
from app.models.task import Base
from app.database import engine

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Task API with Postgres" , version="1.1")

@app.get("/")
def home():
    return {
        "name": "Task API",
        "version": "1.0",
        "endpoints": ["/tasks"]
    }

@app.get("/health")
def health():
    return {
        "status":"ok"
    }

app.include_router(router)