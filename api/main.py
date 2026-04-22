# This file contains the definition of the FastAPI Instance
from fastapi import FastAPI
from api.task.router import router as task_router
from api.project.router import router as project_router

app = FastAPI()


app.include_router(project_router)
app.include_router(task_router)
