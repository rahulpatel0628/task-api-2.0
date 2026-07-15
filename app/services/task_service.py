from app.schemas.task import TaskCreate, TaskUpdate

class TaskService():
    
    def __init__(self, repository):
        self.repository = repository

    def get_all_tasks(self):
        return self.repository.get_all()
    
    def get_task(self,task_id: int):
        return self.repository.get_by_id(task_id)
    
    def create_task(self,task: TaskCreate):
        return self.repository.create(task)
    
    def update_task(self,task_id: int,task: TaskUpdate):
        return self.repository.update(task_id, task)
    
    def delete_task(self,task_id: int):
        return self.repository.delete(task_id)