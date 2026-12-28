from fastapi import FastAPI
from pydantic import BaseModel
from importlib.metadata import version

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok", "version": version("todo-api")}

class Task(BaseModel):
    title: str

tasks: list[Task] = []

@app.post("/tasks", status_code=201)
def add_task(task: Task):
    tasks.append(task)
    return task

@app.get("/tasks")
def list_tasks():
    return tasks
