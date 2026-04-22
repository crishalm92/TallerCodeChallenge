# This repo contains the postgresql implementation of the repository layer for thetask abstract repository
from domain.repository.models import Task
from domain.use_cases.task_use_case import TaskRepository
from sqlalchemy import select


class PostgresTaskRepository(TaskRepository):

    def __init__(self, session):
        self.session = session

    async def add_task(self, task: Task):
        self.session.add(task)
        await self.session.commit()
        await self.session.refresh(task)
        return task

    async def get_task(self, task_id):
        result = await self.session.execute(select(Task).where(Task.id == task_id))
        return result.scalar_one_or_none()

    async def get_tasks_by_project(self, project_id: int):
        result = await self.session.execute(select(Task).where(Task.project_id == project_id))
        return result.scalars().all()

    
    async def update_task(self, task: Task):
        await self.session.commit()
        return task

    
    async def delete_task(self, task_id):
        task = await self.session.execute(select(Task).where(Task.id == task_id))
        task = task.scalar_one_or_none()
        if task:
            await self.session.delete(task)
            await self.session.commit()
            return True
        return False
