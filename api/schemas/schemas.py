# This class contains all the required Pydantic schemas needed for the different endpoints
from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class Project(BaseModel):
    id: int
    name: str
    description: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True


class Task(BaseModel):
    id: int
    project_id: int
    title: str
    priority: int
    due_date: Optional[datetime] = None
    completed: Optional[int] = None

    class Config:
        from_attributes = True


class CreateProjectRequest(BaseModel):
    name: str
    description: Optional[str] = None


class CreateTaskRequest(BaseModel):
    title: str
    priority: int = 0
    due_date: Optional[datetime] = None


class UpdateTaskRequest(BaseModel):
    title: str
    priority: int
    due_date: Optional[datetime] = None
    completed: Optional[bool] = None
    