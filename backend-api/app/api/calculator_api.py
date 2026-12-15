"""FastAPI app exposing the calculator functions."""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from app.core.calculator import add, subtract, multiply, calculate
from app.core.db import save_calculation, recent_calculations

app = FastAPI(title="Calculator API", version="1.0.0")


class Operands(BaseModel):
    a: float
    b: float


class Result(BaseModel):
    operation: str
    a: float
    b: float
    result: float


def _respond(operation: str, func, body: Operands) -> Result:
    value = func(body.a, body.b)
    save_calculation(operation, body.a, body.b, value)
    return Result(operation=operation, a=body.a, b=body.b, result=value)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/add", response_model=Result)
def add_endpoint(body: Operands):
    return _respond("add", add, body)


@app.post("/subtract", response_model=Result)
def subtract_endpoint(body: Operands):
    return _respond("subtract", subtract, body)


@app.post("/multiply", response_model=Result)
def multiply_endpoint(body: Operands):
    return _respond("multiply", multiply, body)


# Browser-friendly GET versions: /add?a=2&b=3 (no operator symbols needed).
@app.get("/add", response_model=Result)
def add_get(a: float, b: float):
    return _respond("add", add, Operands(a=a, b=b))


@app.get("/subtract", response_model=Result)
def subtract_get(a: float, b: float):
    return _respond("subtract", subtract, Operands(a=a, b=b))


@app.get("/multiply", response_model=Result)
def multiply_get(a: float, b: float):
    return _respond("multiply", multiply, Operands(a=a, b=b))


@app.get("/calculate", response_model=Result)
def calculate_endpoint(a: float, op: str, b: float):
    """Generic endpoint. `op` is one of +, -, * (encode '+' as %2B in URLs)."""
    try:
        value = calculate(a, op, b)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    save_calculation(op, a, b, value)
    return Result(operation=op, a=a, b=b, result=value)


@app.get("/history")
def history(limit: int = 20):
    """Most recent stored calculations (empty list when no database is configured)."""
    try:
        return recent_calculations(min(max(limit, 1), 100))
    except Exception:
        raise HTTPException(status_code=503, detail="Database unavailable")
