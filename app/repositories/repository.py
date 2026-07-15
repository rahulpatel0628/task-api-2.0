from abc import ABC, abstractmethod
from app.schemas.task import TaskCreate, TaskUpdate

class TaskRepository(ABC):

    @abstractmethod
    def get_all(self):
        pass

    @abstractmethod
    def get_by_id(self, task_id: int):
        pass

    @abstractmethod
    def create(self, task: TaskCreate):
        pass

    @abstractmethod
    def update(self,task_id: int,task: TaskUpdate):
        pass

    @abstractmethod
    def delete(self,task_id: int):
        pass