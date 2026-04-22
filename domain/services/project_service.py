# Real implementation from the use case definition of the project methods
from domain.repository.models import Project as ProjectModel
from domain.use_cases.project_use_case import ProjectUseCase, ProjectRepository
    

class ProjectService(ProjectUseCase):
    def __init__(self, project_repository: ProjectRepository):
        self.project_repository = project_repository

    async def create_project(self, name, description=None) -> dict:
        project = ProjectModel(
            name=name,
            description=description
        )
        created = await self.project_repository.create_project(project)
        return {
            "id": created.id,
            "name": created.name,
            "description": created.description,
            "created_at": created.created_at
        }

    async def get_project(self, project_id: int) -> dict:
        project = await self.project_repository.get_project(project_id)
        if project:
            return {
                "id": project.id,
                "name": project.name,
                "description": project.description,
                "created_at": project.created_at
            }
        return None

    async def update_project(self, project_id: int, name=None, description=None) -> dict:
        project = await self.project_repository.get_project(project_id)
        if not project:
            return None
        if name:
            project.name = name
        if description:
            project.description = description
        result = {
            "id": project.id,
            "name": project.name,
            "description": project.description,
            "created_at": project.created_at
        }
        await self.project_repository.update_project(project)
        return result

    async def delete_project(self, project_id: int) -> bool:
        return await self.project_repository.delete_project(project_id)