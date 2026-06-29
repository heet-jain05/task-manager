from datetime import date, datetime

from typing import Optional

from pydantic import BaseModel

class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None
    priority: int = 3
    assignee_id: Optional[int] = None
    due_date: Optional[date] = None

class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None
    priority: Optional[int] = None
    assignee_id: Optional[int] = None
    due_date: Optional[date] = None

class TaskStatusUpdate(BaseModel):
    status: str

class TaskResponse(BaseModel):
    id: int
    title: str
    description: Optional[str]
    status: str
    priority: int
    assignee_id: Optional[int]
    project_id: int
    due_date: Optional[date]
    created_at: datetime

    class Config:
        from_attributes = True
