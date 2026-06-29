from fastapi import APIRouter, Depends, HTTPException, Query

from sqlalchemy.orm import Session

from app.core.database import get_db

from app.core.dependencies import get_current_user

from app.models.project import Project

from app.models.task import Task

from app.models.user import User

from app.schemas.project import ProjectCreate, ProjectResponse

from app.schemas.task import TaskCreate, TaskResponse

router = APIRouter(prefix="/projects", tags=["Projects"])


@router.post("", response_model=ProjectResponse)
def create_project(
    project_data: ProjectCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    new_project = Project(
        name=project_data.name,
        description=project_data.description,
        owner_id=current_user.id,
    )

    db.add(new_project)

    db.commit()

    db.refresh(new_project)

    return new_project


@router.get("", response_model=list[ProjectResponse])
def get_projects(
    db: Session = Depends(get_db), current_user: User = Depends(get_current_user)
):
    projects = db.query(Project).filter(Project.owner_id == current_user.id).all()

    return projects


@router.post("/{project_id}/tasks", response_model=TaskResponse)
def create_task(
    project_id: int,
    task_data: TaskCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    project = db.query(Project).filter(Project.id == project_id).first()

    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    if project.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized")

    new_task = Task(
        title=task_data.title,
        description=task_data.description,
        priority=task_data.priority,
        assignee_id=task_data.assignee_id,
        due_date=task_data.due_date,
        project_id=project_id,
    )

    db.add(new_task)

    db.commit()

    db.refresh(new_task)

    return new_task

@router.get("/{project_id}/tasks", response_model=list[TaskResponse])
def get_project_tasks(
    project_id: int,
    status: str | None = Query(None),
    assignee_id: int | None = Query(None),
    page: int = 1,
    limit: int = 10,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    project = db.query(Project).filter(Project.id == project_id).first()

    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    if project.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized")

    query = db.query(Task).filter(Task.project_id == project_id)

    if status:
        query = query.filter(Task.status == status)

    if assignee_id:
        query = query.filter(Task.assignee_id == assignee_id)

    skip = (page - 1) * limit

    tasks = query.offset(skip).limit(limit).all()

    return tasks
