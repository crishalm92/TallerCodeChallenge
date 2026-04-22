

from datetime import datetime
from uuid import UUID


class Project:
    def __init__(self, name: str, description: str = None, id: UUID=None):
        self.id = id
        self.name = name
        self.description = description
        self.created_at = datetime.now()
        

class Task:    
    def __init__(
            self, project: Project, 
            title: str, priority: int = 0, 
            due_date: datetime = None, id: UUID=None):
        self.id = id
        self.project = project
        self.title = title
        self.priority = priority
        self.completed = False
        self.due_date = due_date
