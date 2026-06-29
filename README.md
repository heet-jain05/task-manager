# Task Manager

A production-ready Task Management REST API built using FastAPI, PostgreSQL, SQLAlchemy, JWT Authentication, Alembic Migrations, and Docker.

## Features

- User Registration and Authentication
- JWT-based Authorization
- Create, Read, Update and Delete Tasks
- PostgreSQL Database Integration
- SQLAlchemy ORM
- Alembic Database Migrations
- Docker Support
- Input Validation using Pydantic
- Automated API Documentation
- Unit Testing with Pytest

## Tech Stack

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Alembic
- JWT Authentication
- Docker
- Pytest
- uv

## Project Structure

```text
task-manager/
│
├── app/
│   ├── api/
│   ├── core/
│   ├── models/
│   ├── schemas/
│   ├── tests/
│   └── main.py
│
├── alembic/
├── Dockerfile
├── docker-compose.yml
├── pyproject.toml
├── alembic.ini
├── pytest.ini
├── uv.lock
└── README.md
```

## Run Locally

### Install dependencies

```bash
uv sync
```

### Start PostgreSQL

```bash
docker compose up -d
```

### Run migrations

```bash
alembic upgrade head
```

### Start server

```bash
uv run uvicorn app.main:app --reload
```

## API Documentation

Swagger UI:

```text
http://localhost:8000/docs
```

ReDoc:

```text
http://localhost:8000/redoc
```

## Author

**Heet Jain**