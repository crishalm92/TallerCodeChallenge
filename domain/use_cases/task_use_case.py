# This class represents the abstract class for Task Use Cases, defining the interface for task-related operations.
from abc import ABC, abstractmethod
from domain.models import Project, Task


class TaskUseCase(ABC):
    @abstractmethod
    def create_task(self, project: Project, title, priority=0, due_date=None):
        pass

    @abstractmethod
    def get_tasks_by_project(self, project_id: int):
        pass
    
    @abstractmethod
    def update_task(self, task_id: int, title=None, priority=None, due_date=None, completed=None, project=None):
        pass

    @abstractmethod
    def delete_task(self, task_id):
        pass
    

# Same for the repositorty layer

class TaskRepository(ABC):

    @abstractmethod
    def add_task(self, task: Task):
        pass

    @abstractmethod
    def get_tasks_by_project(self, project: Project):
        pass

    @abstractmethod
    def update_task(self, task: Task):
        pass

    @abstractmethod
    def delete_task(self, task_id):
        pass