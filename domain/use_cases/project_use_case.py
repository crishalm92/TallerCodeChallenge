# This class represents the abstract class for project Use Cases, defining the interface for project-related operations.
from abc import ABC, abstractmethod
from domain.models import Project


class ProjectUseCase(ABC):
    @abstractmethod
    def create_project(self, name, description=None) -> Project:
        pass

    @abstractmethod 
    def get_project(self, project_id: int) -> Project:
        pass

    @abstractmethod
    def update_project(self, project_id: int, name=None, description=None) -> Project:
        pass

    @abstractmethod
    def delete_project(self, project_id: int) -> bool:
        pass


# Same for the repositorty layer
class ProjectRepository(ABC):
    @abstractmethod
    def create_project(self, project):
        pass

    @abstractmethod
    def get_project(self, project_id):
        pass

    @abstractmethod
    def update_project(self, project):
        pass

    @abstractmethod
    def delete_project(self, project_id):
        pass
