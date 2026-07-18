from fastapi import APIRouter, HTTPException, status
from typing import List

from app.schemas.task import Task, TaskCreate, TaskUpdate

router = APIRouter(
    prefix="/tasks",
    tags=["Tasks"]
)

# In-memory database
tasks: List[Task] = [
    Task(id=1, title="Learn FastAPI", done=False),
    Task(id=2, title="Build CRUD API", done=False),
    Task(id=3, title="Push project to GitHub", done=True),
]


def get_task_by_id(task_id: int):
    for task in tasks:
        if task.id == task_id:
            return task
    return None


@router.get(
    "/",
    response_model=List[Task],
    summary="Get all tasks",
    description="Retrieve all tasks from the in-memory database."
)
def get_tasks():
    return tasks


@router.get(
    "/{task_id}",
    response_model=Task,
    summary="Get a task by ID",
    description="Retrieve a single task using its ID."
)
def get_task(task_id: int):
    task = get_task_by_id(task_id)

    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task {task_id} not found"
        )

    return task


@router.post(
    "/",
    response_model=Task,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new task",
    description="Create a new task and add it to the in-memory database."
)
def create_task(task: TaskCreate):
    new_task = Task(
        id=len(tasks) + 1,
        title=task.title,
        done=False
    )

    tasks.append(new_task)

    return new_task


@router.put(
    "/{task_id}",
    response_model=Task,
    summary="Update a task",
    description="Update an existing task."
)
def update_task(task_id: int, updated_task: TaskUpdate):
    task = get_task_by_id(task_id)

    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task {task_id} not found"
        )

    if updated_task.title is not None:
        task.title = updated_task.title

    if updated_task.done is not None:
        task.done = updated_task.done

    return task


@router.delete(
    "/{task_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete a task",
    description="Delete a task using its ID."
)
def delete_task(task_id: int):
    task = get_task_by_id(task_id)

    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task {task_id} not found"
        )

    tasks.remove(task)