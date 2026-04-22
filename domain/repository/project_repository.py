# This repo contains the postgresql implementation of the repository layer for the project abstract repository

from domain.repository.models import Project as ProjectModel
from domain.use_cases.project_use_case import ProjectRepository
from sqlalchemy import select


class PostgresProjectRepository(ProjectRepository):

    def __init__(self, session):
        self.session = session

    async def create_project(self, project):
        self.session.add(project)
        await self.session.commit()
        await self.session.refresh(project)
        return project

    async def get_project(self, project_id):
        result = await self.session.execute(select(ProjectModel).where(ProjectModel.id == project_id))
        return result.scalar_one_or_none()

    async def update_project(self, project):
        await self.session.commit()
        return project

    async def delete_project(self, project_id):
        project = await self.get_project(project_id)
        if project:
            await self.session.delete(project)
            await self.session.commit()
            return True
        return False
