from fastapi import FastAPI

from app.api.auth import router as auth_router
from app.api.projects import router as projects_router
from app.api.tasks import router as tasks_router

app = FastAPI(title="Task Manager API", version="1.0.0")

app.include_router(auth_router)
app.include_router(projects_router)
app.include_router(tasks_router)

@app.get("/")
def root():
    return {"message": "Task Manager API Running"}
