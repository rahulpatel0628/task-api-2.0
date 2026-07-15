# Task API - Week 3 (FlyRankAI Backend AI Engineer)

A RESTful Task Management API built with **FastAPI**, **PostgreSQL**, **SQLAlchemy**, and **Docker**.

This project is the Week 3 assignment for the **Backend AI Engineer Internship at FlyRankAI**. The goal is to replace the in-memory data store from Week 2 with a persistent PostgreSQL database while keeping the service and route layers unchanged using the Repository Pattern.

---

## Features

- RESTful CRUD API
- PostgreSQL Database
- SQLAlchemy ORM
- Repository Pattern
- Service Layer
- Docker & Docker Compose
- Environment Variables (.env)
- Automatic Swagger Documentation
- Persistent Storage using Docker Volumes

---

## Tech Stack

- Python 3.11+
- FastAPI
- PostgreSQL
- SQLAlchemy
- Docker
- Docker Compose
- Pydantic
- Uvicorn

---

## Project Structure

```
task-api/
│
├── app/
│   ├── api/
│   ├── models/
│   ├── repositories/
│   ├── routes/
│   ├── schemas/
│   ├── services/
│   ├── config.py
│   ├── database.py
│   └── main.py
│
├── sql/
│   └── init.sql
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env.example
├── README.md
└── .gitignore
```

---

# Installation

## Clone Repository

```bash
git clone https://github.com/rahulpatel0628/task-api.git
cd task-api
```

---

## Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configure Environment Variables

Create a `.env` file.

Example:

```env
DATABASE_URL=postgresql://postgres:password@db:5432/taskdb
```

---

## Run using Docker (Recommended)

Build and start the application together with PostgreSQL:

```bash
docker compose up --build
```

The application will be available at:

```
http://localhost:8000
```

Swagger UI:

```
http://localhost:8000/docs
```

---

## API Endpoints

| Method | Endpoint | Description | Response |
|---------|----------|-------------|----------|
| GET | `/` | API Information | 200 |
| GET | `/health` | Health Check | 200 |
| GET | `/tasks` | Get All Tasks | 200 |
| GET | `/tasks/{id}` | Get Task by ID | 200 / 404 |
| POST | `/tasks` | Create Task | 201 |
| PUT | `/tasks/{id}` | Update Task | 200 / 404 |
| DELETE | `/tasks/{id}` | Delete Task | 204 / 404 |

---

## Example Request

### Create Task

```http
POST /tasks
```

Body

```json
{
    "title":"Learn Docker"
}
```

Response

```json
{
    "id":1,
    "title":"Learn Docker",
    "done":false
}
```

---

## Example curl Command

```bash
curl -X POST http://localhost:8000/tasks \
-H "Content-Type: application/json" \
-d "{\"title\":\"Learn Docker\"}"
```

---

## Swagger Documentation

FastAPI automatically generates interactive API documentation.

Open:

```
http://localhost:8000/docs

```
---

## Database

This project uses **PostgreSQL** running inside Docker.

Database initialization is handled automatically using:

```
sql/init.sql
```

Data is stored inside a Docker Volume, so restarting containers does **not** delete existing tasks.

---

## Repository Pattern

The application follows a layered architecture.

```
Client
   │
   ▼
Routes
   │
   ▼
Service Layer
   │
   ▼
Repository Interface
   │
   ▼
PostgreSQL Repository
   │
   ▼
PostgreSQL Database
```

Because the service depends only on the repository interface, switching from an in-memory repository to PostgreSQL requires changing only the repository implementation.

---

## Persistence Test

1. Start the application.

```
docker compose up
```

2. Create a task.

3. Verify it exists.

```
GET /tasks
```

4. Stop containers.

```
docker compose down
```

5. Start again.

```
docker compose up
```

6. Call

```
GET /tasks
```

The task still exists because PostgreSQL stores data in a Docker Volume.

---

## Learning

During this project, I learned how to integrate FastAPI with PostgreSQL using SQLAlchemy, containerize applications using Docker, manage environment variables securely with `.env`, and implement the Repository Pattern for better separation of concerns. I also learned how Docker volumes provide persistent storage and how Docker Compose simplifies running multiple services together.


## Author

**Rahul Patel**

Backend AI Engineer Intern — FlyRankAI

GitHub: https://github.com/rahulpatel0628

LinkedIn: https://www.linkedin.com/in/rahulpatel0628

---

## License

This project is created for learning purposes as part of the FlyRankAI Backend AI Engineer Internship.