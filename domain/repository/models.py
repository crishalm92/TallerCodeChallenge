# Models definition using SQLAlchemy for the Project and Task entities.
from datetime import datetime
from sqlalchemy import Column, DateTime, Integer, String

from domain.repository.config import Base

class Project(Base):
    __tablename__ = 'projects'

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    description = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.now)


class Task(Base):
    __tablename__ = 'tasks'

    id = Column(Integer, primary_key=True)
    project_id = Column(Integer, nullable=False, index=True) # Adding index for faster lookups by project_id
    title = Column(String, nullable=False)
    priority = Column(Integer, default=0, index=True) # Same index for priority
    completed = Column(Integer, default=0)  # 0 for False, 1 for True
    due_date = Column(DateTime, nullable=True)
