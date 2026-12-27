# Invoice Validation API

A containerized REST API for financial invoice ingestion, validation, duplicate detection and database persistence.

## Features

- REST API built with FastAPI
- Financial data validation using Pydantic
- Duplicate invoice detection
- Database persistence using SQLAlchemy and SQLite
- Automated integration testing with pytest
- Docker containerization
- Continuous integration using GitHub Actions
- Interactive Swagger API documentation

## Architecture

```text
Client / Swagger
       |
   FastAPI
       |
Pydantic Validation
       |
  Service Layer
       |
   SQLAlchemy
       |
     SQLite
```

## Technology Stack

Python, FastAPI, Pydantic, SQLAlchemy, SQLite, pytest, Docker, GitHub Actions.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /health | Application health check |
| POST | /invoices | Create and validate an invoice |
| GET | /invoices | Retrieve all invoices |
| GET | /invoices/{invoice_id} | Retrieve an individual invoice |

## Run Locally

```bash
# Install dependencies
python -m pip install -r requirements.txt

# Start the application
python -m uvicorn app.main:app --reload
```

API documentation: http://localhost:8000/docs

## Run with Docker

```bash
# Build the Docker image
docker build -t invoice-validation-api:1.0 .

# Start the container
docker run -d -p 8002:8000 --name invoice-api invoice-validation-api:1.0
```

API documentation: http://localhost:8002/docs

## Automated Testing

```bash
# Execute integration tests
python -m pytest -v
```

Seven automated tests cover application health, invoice creation, duplicate detection, invalid amounts, invoice retrieval and missing records.

## Continuous Integration

GitHub Actions installs dependencies, executes automated tests and verifies the Docker image build on pushes and pull requests.

## Scope and Limitations

This project uses synthetic financial data for demonstration purposes. Authentication, production database infrastructure, persistent container storage and cloud deployment are outside the current scope.