# Real implementation from the use case definition of the task methods}

from domain.repository.models import Task as TaskModel
from domain.use_cases.task_use_case import TaskUseCase, TaskRepository


class TaskService(TaskUseCase):
    def __init__(self, task_repository: TaskRepository):
        self.task_repository = task_repository

    async def create_task(self, project_id, title, priority=0, due_date=None) -> dict:
        task = TaskModel(
            project_id=project_id,
            title=title,
            priority=priority,
            due_date=due_date
        )
        created = await self.task_repository.add_task(task)
        return {
            "id": created.id,
            "project_id": created.project_id,
            "title": created.title,
            "priority": created.priority,
            "due_date": created.due_date,
            "completed": created.completed
        }

    async def get_tasks_by_project(self, project_id: int) -> list:
        tasks = await self.task_repository.get_tasks_by_project(project_id)
        return [
            {
                "id": t.id,
                "project_id": t.project_id,
                "title": t.title,
                "priority": t.priority,
                "due_date": t.due_date,
                "completed": t.completed
            } for t in tasks
        ]

    async def update_task(self, task_id: int, title=None, priority=None, due_date=None, completed=None) -> dict:
        task = await self.task_repository.get_task(task_id)
        if not task:
            return None
        if title:
            task.title = title
        if priority is not None:
            task.priority = priority
        if due_date is not None:
            task.due_date = due_date
        if completed is not None:
            task.completed = completed
        result = {
            "id": task.id,
            "project_id": task.project_id,
            "title": task.title,
            "priority": task.priority,
            "due_date": task.due_date,
            "completed": task.completed
        }
        await self.task_repository.update_task(task)
        return result

    async def delete_task(self, task_id) -> bool:
        return await self.task_repository.delete_task(task_id)