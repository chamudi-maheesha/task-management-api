
# pyrefly: ignore[missing-import]
from fastapi import FastAPI

app = FastAPI()

# Temporary task storage
tasks = []

# Home endpoint
@app.get("/")
def home():
    return {"message": "Welcome to Task Management API"}


# CREATE - Add a new task
@app.post("/tasks")
def create_task(task: dict):
    tasks.append(task)
    return {
        "message": "Task created successfully",
        "task": task
    }


# READ - Get all tasks
@app.get("/tasks")
def get_tasks():
    return tasks


# UPDATE - Update a task
@app.put("/tasks/{task_id}")
def update_task(task_id: int, updated_task: dict):
    if task_id < 0 or task_id >= len(tasks):
        return {"message": "Task not found"}

    tasks[task_id] = updated_task

    return {
        "message": "Task updated successfully",
        "task": updated_task
    }


# DELETE - Delete a task
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    if task_id < 0 or task_id >= len(tasks):
        return {"message": "Task not found"}

    deleted_task = tasks.pop(task_id)

    return {
        "message": "Task deleted successfully",
        "task": deleted_task
    }


# Health check
@app.get("/health")
def health_check():
    return {"status": "healthy"}
