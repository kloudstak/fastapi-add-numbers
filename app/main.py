from fastapi import FastAPI

app = FastAPI()


@app.get("/add")
def add(a: float, b: float):
    return {"result": a + b}


@app.get("/health")
def health():
    return {"status": "ok"}
