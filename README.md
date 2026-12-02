# fastapi-add-numbers

A tiny FastAPI service that adds two numbers.

## Endpoints

### `GET /add?a=<number>&b=<number>`

Returns the sum of `a` and `b`.

```
GET /add?a=2&b=3        → {"result": 5.0}
GET /add?a=-1.5&b=0.5   → {"result": -1.0}
```

Invalid or missing parameters return a `422 Unprocessable Entity`.

### `GET /health`

```
GET /health  → {"status": "ok"}
```

## Setup

Requires Python 3.12.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
uvicorn app.main:app --reload
```

The interactive API docs are available at `http://127.0.0.1:8000/docs`.

## Test

```bash
pytest
```
