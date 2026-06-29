from datetime import datetime

from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Date, Enum

from sqlalchemy.orm import relationship

from app.core.database import Base

import enum

class TaskStatus(str, enum.Enum):
    todo = "todo"
    in_progress = "in_progress"
    done = "done"

class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String, nullable=False)

    description = Column(String, nullable=True)

    status = Column(Enum(TaskStatus), default=TaskStatus.todo, nullable=False)

    priority = Column(Integer, default=3)

    assignee_id = Column(Integer, ForeignKey("users.id"), nullable=True)

    project_id = Column(Integer, ForeignKey("projects.id"), nullable=False)

    due_date = Column(Date, nullable=True)

    created_at = Column(DateTime, default=datetime.utcnow)

    assignee = relationship("User", back_populates="assigned_tasks")

    project = relationship("Project", back_populates="tasks")
