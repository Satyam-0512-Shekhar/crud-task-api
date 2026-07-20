from fastapi import APIRouter, HTTPException, status, BackgroundTasks
from typing import List
import time

from app.schemas.task import (
    Task,
    TaskCreate,
    TaskUpdate,
    JobResponse,
    JobStatus,
)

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

# In-memory job storage
jobs = {}
job_counter = 1


def get_task_by_id(task_id: int):
    for task in tasks:
        if task.id == task_id:
            return task
    return None


def process_job(job_id: int, title: str):
    try:
        jobs[job_id]["status"] = "running"

        # Simulate a slow AI task
        time.sleep(10)

        jobs[job_id]["status"] = "completed"
        jobs[job_id]["result"] = f"Task '{title}' processed successfully."

    except Exception as e:
        jobs[job_id]["status"] = "failed"
        jobs[job_id]["result"] = str(e)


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
    response_model=JobResponse,
    status_code=status.HTTP_202_ACCEPTED,
    summary="Create a background job",
    description="Creates a task and processes it in the background."
)
def create_task(task: TaskCreate, background_tasks: BackgroundTasks):
    global job_counter

    # Create the task immediately
    new_task = Task(
        id=len(tasks) + 1,
        title=task.title,
        done=False
    )

    tasks.append(new_task)

    # Create background job
    job_id = job_counter
    job_counter += 1

    jobs[job_id] = {
        "status": "pending",
        "result": None
    }

    # Run the slow operation in the background
    background_tasks.add_task(process_job, job_id, task.title)

    return JobResponse(
        job_id=job_id,
        status="pending"
    )


@router.get(
    "/jobs/{job_id}",
    response_model=JobStatus,
    summary="Get job status",
    description="Check the status of a background job."
)
def get_job_status(job_id: int):
    if job_id not in jobs:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found"
        )

    return JobStatus(
        job_id=job_id,
        status=jobs[job_id]["status"],
        result=jobs[job_id]["result"]
    )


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