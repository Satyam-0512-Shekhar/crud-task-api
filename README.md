# Task API

A simple CRUD (Create, Read, Update, Delete) REST API built with **FastAPI** for the **FlyRank Backend Engineering Internship - Week 2 Assignment**.

---

## Features

- Create a task
- View all tasks
- View a task by ID
- Update a task
- Delete a task
- Automatic Swagger UI documentation
- Input validation using Pydantic
- Proper HTTP status codes
- In-memory data storage (No Database)

---

## Tech Stack

- Python 3.10+
- FastAPI
- Uvicorn
- Pydantic

---

## Project Structure

```
CRUD App/
│
├── app/
│   ├── main.py
│   ├── models/
│   │   └── __init__.py
│   ├── routers/
│   │   ├── __init__.py
│   │   └── tasks.py
│   └── schemas/
│       ├── __init__.py
│       └── task.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Installation

Clone the repository

```bash
git clone https://github.com/Satyam-0512-Shekhar/crud-app.git
```

Move into the project

```bash
cd CRUD-App
```

Create a virtual environment

### Windows

```bash
python -m venv .venv
```

Activate it

```bash
.venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Server

```bash
uvicorn app.main:app --reload
```

Server will start at

```
http://127.0.0.1:8000
```

---

## Swagger Documentation

FastAPI automatically generates Swagger UI.

Open

```
http://127.0.0.1:8000/docs
```

Interactive API documentation is available here.

---

# API Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | / | API Information |
| GET | /health | Health Check |
| GET | /tasks | Get all tasks |
| GET | /tasks/{id} | Get task by ID |
| POST | /tasks | Create task |
| PUT | /tasks/{id} | Update task |
| DELETE | /tasks/{id} | Delete task |

---

## Example Request

### Create Task

```http
POST /tasks
```

Body

```json
{
    "title": "Complete Assignment"
}
```

Response

```json
{
    "id": 4,
    "title": "Complete Assignment",
    "done": false
}
```

---

## Example cURL

### Get All Tasks

```bash
curl -X GET http://127.0.0.1:8000/tasks
```

### Create Task

```bash
curl -X POST http://127.0.0.1:8000/tasks \
-H "Content-Type: application/json" \
-d "{\"title\":\"Learn FastAPI\"}"
```

### Update Task

```bash
curl -X PUT http://127.0.0.1:8000/tasks/1 \
-H "Content-Type: application/json" \
-d "{\"title\":\"Master FastAPI\",\"done\":true}"
```

### Delete Task

```bash
curl -X DELETE http://127.0.0.1:8000/tasks/1
```

---

## HTTP Status Codes

| Code | Meaning |
|------|---------|
| 200 | OK |
| 201 | Created |
| 204 | No Content |
| 400 | Bad Request |
| 404 | Not Found |

---

## Testing

Open Swagger UI

```
http://127.0.0.1:8000/docs
```

Test every endpoint using the **Try it out** button.

---

## Future Improvements

- PostgreSQL Database
- SQLAlchemy ORM
- Authentication (JWT)
- User Accounts
- Docker Support
- Unit Testing
- Pagination
- Search & Filtering

---

## Assignment Requirements

- ✔ CRUD Operations
- ✔ REST API
- ✔ FastAPI
- ✔ Swagger Documentation
- ✔ Input Validation
- ✔ Proper HTTP Status Codes
- ✔ In-memory Storage
- ✔ GitHub Ready

---

## API Preview

### Swagger UI

![Swagger UI](docs/swagger-ui.png)

### CRUD Endpoints

- GET /tasks
- GET /tasks/{task_id}
- POST /tasks
- PUT /tasks/{task_id}
- DELETE /tasks/{task_id}

## Author

**Satyam**

Backend Engineering Internship Assignment
FlyRank AI