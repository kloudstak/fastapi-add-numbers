# Project Brief: fastapi-add-numbers

## Goal

A small FastAPI service that adds two numbers.

## Endpoints

### `GET /add?a=<number>&b=<number>`

Returns:
```json
{"result": <a+b>}
```

Invalid input returns a clear 422 error.

### `GET /health`

Returns:
```json
{"status": "ok"}
```

## Stack

- Python 3.12
- FastAPI
- Uvicorn
- pytest

## Issues (in order)

1. Project skeleton and dependencies
2. The add endpoint
3. Health endpoint and input validation
4. Tests with pytest
5. README with run and test instructions

## Definition of Done

The service runs locally, tests pass, and each issue closes through a pull request that the owner (Hemang) reviews and merges.

## Out of Scope

- Authentication
- Database
- Docker
- Deployment
