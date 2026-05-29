# Task Manager API — CI/CD Microservices

A RESTful Task Manager API built with FastAPI, containerized with 
Docker, and deployed with automated CI/CD using GitHub Actions.

## Features
- Full CRUD operations for task management
- Automated testing with Pytest
- Containerized with Docker
- CI/CD pipeline with GitHub Actions

## Tech Stack
- FastAPI (REST API)
- SQLite (database)
- Docker (containerization)
- GitHub Actions (CI/CD)
- Pytest (testing)

## Setup

1. Install dependencies:
   pip install -r requirements.txt

2. Run the API:
   python -m uvicorn main:app --reload

3. Open API docs:
   http://localhost:8000/docs

## Run Tests
   pytest test_main.py -v

## Docker
   docker build -t task-manager-api .
   docker run -p 8000:8000 task-manager-api