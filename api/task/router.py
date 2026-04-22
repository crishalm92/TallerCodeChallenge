# Implements the endpoints associated with the task entity, which are related to the project endpoints
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from domain.services.task_service import TaskService
from domain.repository.task_repository import PostgresTaskRepository
from domain.repository.config import get_db
from api.schemas.schemas import UpdateTaskRequest, Task


router = APIRouter(
    prefix="/tasks",
    tags=["tasks"],
)

# Dependency to get the task service with session
def get_task_service(db: AsyncSession = Depends(get_db)) -> TaskService:
    repo = PostgresTaskRepository(db)
    return TaskService(repo)

"""
PUT /tasks/{task_id} - Update a task.

DELETE /tasks/{task_id} - Delete a task.
"""

@router.put("/{task_id}")
async def update_task(task_id: int, update_task_request: UpdateTaskRequest, service: TaskService = Depends(get_task_service)) -> Task:
    title = update_task_request.title
    priority = update_task_request.priority
    due_date = update_task_request.due_date
    completed = update_task_request.completed
    result = await service.update_task(task_id, title=title, priority=priority, due_date=due_date, completed=completed)
    if not result:
        raise HTTPException(status_code=404, detail="Task not found")
    return result

@router.delete("/{task_id}")
async def delete_task(task_id: int, service: TaskService = Depends(get_task_service)):
    if not await service.delete_task(task_id):
        raise HTTPException(status_code=404, detail="Task not found")
    return {"message": "Task deleted"}
