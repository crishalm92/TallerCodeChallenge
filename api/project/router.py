# Definition of the specific routers for the project endpoints
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from domain.services.project_service import ProjectService
from domain.services.task_service import TaskService
from domain.repository.project_repository import PostgresProjectRepository
from domain.repository.task_repository import PostgresTaskRepository
from domain.repository.config import get_db
from api.schemas.schemas import CreateProjectRequest, Project, CreateTaskRequest, Task

router = APIRouter(
    prefix="/projects",
    tags=["projects"],
)

# Dependency to get the project service with session
def get_project_service(db: AsyncSession = Depends(get_db)) -> ProjectService:
    repo = PostgresProjectRepository(db)
    return ProjectService(repo)

# Dependency to get the task service with session
def get_task_service(db: AsyncSession = Depends(get_db)) -> TaskService:
    repo = PostgresTaskRepository(db)
    return TaskService(repo)

"""
POST /projects/ - Create a new project.
GET /projects/{project_id} - Retrieve project details.
PUT /projects/{project_id} - Update project details.
DELETE /projects/{project_id} - Delete a project.
POST /projects/{project_id}/tasks/ - Add a new task to a project.
GET /projects/{project_id}/tasks/ - List all tasks for a project, sorted by priority (descending). 
"""

@router.post("/")
async def create_project(create_project_request: CreateProjectRequest, service: ProjectService = Depends(get_project_service)) -> Project:
    project = await service.create_project(create_project_request.name, create_project_request.description)
    if project:
        return project
    return {"error": "Failed to create project"}, 400

@router.get("/{project_id}")
async def get_project(project_id: int, service: ProjectService = Depends(get_project_service)) -> Project:
    project = await service.get_project(project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    return project

@router.put("/{project_id}")
async def update_project(project_id: int, create_project_request: CreateProjectRequest, service: ProjectService = Depends(get_project_service)) -> Project:
    result = await service.update_project(
        project_id, 
        name=create_project_request.name, 
        description=create_project_request.description
    )
    if not result:
        raise HTTPException(status_code=404, detail="Project not found")
    return result

@router.delete("/{project_id}")
async def delete_project(project_id: int, service: ProjectService = Depends(get_project_service)):
    if not await service.delete_project(project_id):
        raise HTTPException(status_code=404, detail="Project not found")
    return {"message": "Project deleted"}

@router.post("/{project_id}/tasks/")
async def create_task(project_id: int, create_task_request: CreateTaskRequest, service: TaskService = Depends(get_task_service)) -> Task:
    return await service.create_task(project_id, create_task_request.title, create_task_request.priority, create_task_request.due_date)

@router.get("/{project_id}/tasks/")
async def get_tasks(project_id: int, service: ProjectService = Depends(get_project_service), task_service: TaskService = Depends(get_task_service)):
    project = await service.get_project(project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    tasks = await task_service.get_tasks_by_project(project_id)
    return tasks
    return tasks
    return {"success": "Project deleted"}, 204
