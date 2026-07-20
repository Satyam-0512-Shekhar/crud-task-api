from pydantic import BaseModel, Field
from typing import Optional


class TaskBase(BaseModel):
    title: str = Field(
        ...,
        min_length=1,
        max_length=200,
        description="Title of the task"
    )


class TaskCreate(TaskBase):
    pass


class TaskUpdate(BaseModel):
    title: Optional[str] = None
    done: Optional[bool] = None


class Task(TaskBase):
    id: int
    done: bool

    class Config:
        from_attributes = True


# ---------- Background Job Models ----------

class JobResponse(BaseModel):
    job_id: int
    status: str


class JobStatus(BaseModel):
    job_id: int
    status: str
    result: Optional[str] = None