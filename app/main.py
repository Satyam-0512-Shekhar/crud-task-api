from fastapi import FastAPI

from app.routers.tasks import router as task_router

app = FastAPI(
    title="Task API",
    description="A simple CRUD API built using FastAPI for the FlyRank Backend Internship Assignment.",
    version="1.0.0"
)

app.include_router(task_router)


@app.get(
    "/",
    tags=["Root"],
    summary="API Information",
    description="Returns basic information about the API."
)
def root():
    return {
        "name": "Task API",
        "version": "1.0.0",
        "endpoints": [
            "/tasks",
            "/health",
            "/docs"
        ]
    }


@app.get(
    "/health",
    tags=["Health"],
    summary="Health Check",
    description="Returns the health status of the API."
)
def health():
    return {
        "status": "ok"
    }