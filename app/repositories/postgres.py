from sqlalchemy.orm import Session

from app.models.task import Task
from app.schemas.task import TaskCreate, TaskUpdate
from app.repositories.repository import TaskRepository

class PostgresRepository(TaskRepository):
    def __init__(self, db: Session):
        self.db = db
    
    def get_all(self):
        return self.db.query(Task).all()
    
    def get_by_id(self, task_id):
        return self.db.query(Task).filter(task_id==Task.id).first()
    
    def create(self, task:TaskCreate):
        db_task = Task(
            title=task.title,
            done=False
        )
        self.db.add(db_task)
        self.db.commit()
        self.db.refresh(db_task)
        return db_task
    
    def update(self, task_id: int, task: TaskUpdate):
        db_task = self.get_by_id(task_id)

        if not db_task:
            return None
        if task.title is not None:
            db_task.title = task.title
        if task.done is not None:
            db_task.done = task.done
        
        self.db.commit()
        self.db.refresh(db_task)
        return db_task
    
    def delete(self, task_id):
        db_task = self.get_by_id(task_id)

        if not db_task:
            return None
        self.db.delete(db_task)
        self.db.commit()
        return True

        
