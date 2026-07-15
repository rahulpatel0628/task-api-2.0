from fastapi import APIRouter, HTTPException, status, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.repositories.postgres import PostgresRepository
from app.services.task_service import TaskService
from app.schemas.task import TaskCreate, TaskUpdate

router = APIRouter(prefix="/tasks", tags=["Tasks"])

def get_db():
    db = SessionLocal()
    try: 
        yield db 
    finally:
        db.close()
    
def get_services(db: Session = Depends(get_db)):
    repository = PostgresRepository(db)
    return TaskService(repository)


@router.get("/tasks")
def get_tasks(service: TaskService = Depends(get_services)):
    return service.get_all_tasks()

@router.get("/tasks/{task_id}")
def get_task(task_id: int, services: TaskService = Depends(get_services)):
    task = services.get_task(task_id)
    if task is not None:
        return task
    raise HTTPException(status_code=401, detail=f"Task {task_id} not found")

@router.post("/tasks",status_code=status.HTTP_201_CREATED)
def add_task(task:TaskCreate,services: TaskService = Depends(get_services)):
    
    if task.title.strip() == "":
        raise HTTPException(status_code=400,detail="Task cannot be empty")
    

    return services.create_task(task)

@router.put("/tasks/{task_id}")
def update_task(task_id: int,task: TaskUpdate, services: TaskService = Depends(get_services)):
    
    if task.title is None and task.done is None:
        raise HTTPException(status_code=400,detail="Provide title or done")
    updated = services.update_task(task)
    if updated is None: 
        raise HTTPException(status_code=404,detail=f"Task {task_id} not found")
    return updated

@router.delete('/tasks/{task_id}',status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int, services: TaskService = Depends(get_services)):
    deleted = services.delete_task(task_id)
    if not deleted:
        raise HTTPException(status_code=404,detail=f"Task {task_id} not found")
    return 