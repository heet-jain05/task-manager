from fastapi import APIRouter, Depends, HTTPException

from sqlalchemy.orm import Session

from app.core.database import get_db

from app.core.dependencies import get_current_user

from app.models.task import Task

from app.models.project import Project

from app.models.user import User

from app.schemas.task import TaskUpdate, TaskResponse, TaskStatusUpdate

router = APIRouter(prefix="/tasks", tags=["Tasks"])


def check_task_permission(task: Task, current_user: User):
    project_owner_id = task.project.owner_id

    if current_user.id != project_owner_id and current_user.id != task.assignee_id:
        raise HTTPException(status_code=403, detail="Not authorized")

@router.put("/{task_id}", response_model=TaskResponse)
def update_task(
    task_id: int,
    task_data: TaskUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    task = db.query(Task).filter(Task.id == task_id).first()

    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    check_task_permission(task, current_user)

    update_data = task_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(task, key, value)

    db.commit()

    db.refresh(task)

    return task

@router.patch("/{task_id}/status", response_model=TaskResponse)
def update_task_status(
    task_id: int,
    status_data: TaskStatusUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    task = db.query(Task).filter(Task.id == task_id).first()

    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    check_task_permission(task, current_user)

    task.status = status_data.status

    db.commit()

    db.refresh(task)

    return task

@router.delete("/{task_id}")
def delete_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    task = db.query(Task).filter(Task.id == task_id).first()

    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    check_task_permission(task, current_user)

    db.delete(task)

    db.commit()

    return {"message": "Task deleted successfully"}
