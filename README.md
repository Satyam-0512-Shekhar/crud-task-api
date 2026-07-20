# Task API

A simple CRUD API built using FastAPI for the FlyRank Backend AI Engineering Internship.

## Features

- CRUD operations for tasks
- Interactive Swagger UI
- Background job processing using FastAPI BackgroundTasks
- Job status tracking
- HTTP 202 Accepted responses for asynchronous processing

## Installation

```bash
pip install -r requirements.txt
```

## Run the application

```bash
uvicorn app.main:app --reload
```

## API Documentation

Open:

```
http://127.0.0.1:8000/docs
```

## Available Endpoints

### Tasks

- GET `/tasks`
- GET `/tasks/{task_id}`
- POST `/tasks`
- PUT `/tasks/{task_id}`
- DELETE `/tasks/{task_id}`

### Background Jobs

- GET `/tasks/jobs/{job_id}`

## Background Job Flow

1. Client sends a POST request to `/tasks`.
2. API immediately returns **202 Accepted** with a Job ID.
3. FastAPI processes the task in the background.
4. Client checks `/tasks/jobs/{job_id}` for the job status.
5. Status changes from:
   - pending
   - running
   - completed
   - failed (if an error occurs)