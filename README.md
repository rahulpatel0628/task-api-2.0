# Task API - Week 3 & Week 4 (FlyRankAI Backend AI Engineer)

A production-ready RESTful Task Management API built with **FastAPI**, **PostgreSQL**, **SQLAlchemy**, **Docker**, and **JWT Authentication**.

This project combines the **Week 3** and **Week 4** assignments for the **Backend AI Engineer Internship at FlyRankAI**.

* **Week 3:** Replace the in-memory repository with PostgreSQL using SQLAlchemy while preserving the Repository Pattern.
* **Week 4:** Add secure user authentication with password hashing, JWT access tokens, and protected API endpoints.

---

# Features

### Task Management

* RESTful CRUD API
* PostgreSQL Database
* SQLAlchemy ORM
* Repository Pattern
* Service Layer
* Docker & Docker Compose
* Environment Variables (.env)
* Automatic Swagger Documentation
* Persistent Storage using Docker Volumes

### Authentication (Week 4)

* User Registration
* User Login
* Password Hashing using bcrypt
* JWT Authentication
* Protected Endpoints
* Bearer Token Authorization
* Proper HTTP Status Codes (401 / 403)

---

# Tech Stack

* Python 3.11+
* FastAPI
* PostgreSQL
* SQLAlchemy
* Docker
* Docker Compose
* Pydantic
* Uvicorn
* Passlib (bcrypt)
* Python-JOSE (JWT)
* Python Multipart
* Email Validator

---

# Project Structure

```text
task-api/
│
├── app/
│   ├── api/
│   │   ├── task_api.py
│   │   └── auth_api.py
│   │
│   ├── auth/
│   │   ├── hashing.py
│   │   ├── jwt_handler.py
│   │   └── dependencies.py
│   │
│   ├── models/
│   │   ├── task.py
│   │   └── user.py
│   │
│   ├── repositories/
│   │   ├── repository.py
│   │   ├── postgres.py
│   │   └── user_repository.py
│   │
│   ├── schemas/
│   │   ├── task.py
│   │   └── user.py
│   │
│   ├── services/
│   │   ├── task_service.py
│   │   └── auth_service.py
│   │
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

# Configure Environment Variables

Create a `.env` file.

```env
DATABASE_URL=postgresql://postgres:password@db:5432/taskdb

SECRET_KEY=your_super_secret_key_change_me

ALGORITHM=HS256

ACCESS_TOKEN_EXPIRE_MINUTES=30
```

---

# Run using Docker

Build and start the application together with PostgreSQL.

```bash
docker compose up --build
```

Application

```
http://localhost:8000
```

Swagger UI

```
http://localhost:8000/docs
```

---

# API Endpoints

## General

| Method | Endpoint  | Description     |
| ------ | --------- | --------------- |
| GET    | `/`       | API Information |
| GET    | `/health` | Health Check    |

---

## Authentication

| Method | Endpoint         | Description                        |
| ------ | ---------------- | ---------------------------------- |
| POST   | `/auth/register` | Register User                      |
| POST   | `/auth/login`    | Login User                         |
| GET    | `/auth/me`       | Current Logged-in User (Protected) |

---

## Tasks

| Method | Endpoint      | Description    |
| ------ | ------------- | -------------- |
| GET    | `/tasks`      | Get All Tasks  |
| GET    | `/tasks/{id}` | Get Task by ID |
| POST   | `/tasks`      | Create Task    |
| PUT    | `/tasks/{id}` | Update Task    |
| DELETE | `/tasks/{id}` | Delete Task    |

---

# Authentication Flow

```
Register
    │
    ▼
Hash Password
    │
    ▼
Store User in PostgreSQL
    │
    ▼
Login
    │
    ▼
Verify Password
    │
    ▼
Generate JWT Token
    │
    ▼
Authorization Header
Bearer <token>
    │
    ▼
Protected Routes
```

---

# Example Requests

## Register

```http
POST /auth/register
```

```json
{
    "username":"rahul",
    "email":"rahul@gmail.com",
    "password":"rahul123"
}
```

Response

```json
{
    "id":1,
    "username":"rahul",
    "email":"rahul@gmail.com"
}
```

---

## Login

```http
POST /auth/login
```

```json
{
    "email":"rahul@gmail.com",
    "password":"rahul123"
}
```

Response

```json
{
    "access_token":"eyJhbGc...",
    "token_type":"bearer"
}
```

---

## Access Protected Route

```http
GET /auth/me
```

Header

```http
Authorization: Bearer <access_token>
```

---

## Create Task

```http
POST /tasks
```

```json
{
    "title":"Learn FastAPI Authentication"
}
```

---

# Swagger Documentation

FastAPI automatically generates interactive API documentation.

Open:

```
http://localhost:8000/docs
```

---

# Database

This project uses PostgreSQL running inside Docker.

Database initialization is handled automatically using:

```
sql/init.sql
```

Data is stored in a Docker Volume, ensuring persistence even after restarting containers.

---

# Project Architecture

```
                Client
                   │
                   ▼
             FastAPI Routes
                   │
                   ▼
            Service Layer
                   │
                   ▼
         Repository Pattern
                   │
                   ▼
      PostgreSQL + SQLAlchemy
```

Authentication Flow

```
Client
   │
Bearer Token
   │
   ▼
JWT Verification
   │
   ▼
User Repository
   │
   ▼
Protected Endpoint
```

---

# Security

* Passwords are hashed using **bcrypt**
* JWT Authentication using **python-jose**
* Protected routes require a valid Bearer Token
* Plain-text passwords are never stored
* Proper HTTP responses:

  * 401 Unauthorized
  * 403 Forbidden

---

# Persistence Test

1. Start the application.

```bash
docker compose up
```

2. Register a user.

3. Login and obtain a JWT.

4. Create tasks.

5. Stop containers.

```bash
docker compose down
```

6. Start again.

```bash
docker compose up
```

7. Verify:

* Registered users still exist.
* Tasks are still available.
* PostgreSQL data persists through Docker Volumes.

---

# Learning

Through this project, I gained hands-on experience building a production-style backend using FastAPI and PostgreSQL. I learned how to design applications using the Repository Pattern and Service Layer, integrate SQLAlchemy ORM, manage environment variables securely with `.env`, and containerize applications using Docker and Docker Compose.

Additionally, I implemented secure authentication using password hashing with bcrypt and JWT-based authorization, learned how to protect API endpoints using dependency injection, and understood the importance of proper authentication flows, HTTP status codes, and secure API design.

---

# Author

**Rahul Patel**

Backend AI Engineer Intern — FlyRankAI

GitHub: https://github.com/rahulpatel0628

LinkedIn: https://www.linkedin.com/in/rahulpatel0628

---

# License

This project was created for learning purposes as part of the FlyRankAI Backend AI Engineer Internship.

This README merges the Week 3 and Week 4 work into a single, professional document suitable for your GitHub repository. It reflects both the PostgreSQL migration and the JWT authentication features while keeping the structure clean and ATS/professional-friendly.
