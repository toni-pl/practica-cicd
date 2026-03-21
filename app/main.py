"""FastAPI application with calculator endpoints."""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from app.utils import add, divide, multiply, subtract

# Crear la aplicación FastAPI
app = FastAPI(
    title="Práctica CI/CD API",
    description="API simple para aprender CI/CD con FastAPI",
    version="1.0.0"
)


class CalculatorRequest(BaseModel):
    """Request model for calculator operations."""

    a: float
    b: float


class HealthResponse(BaseModel):
    """Response model for health check."""

    status: str
    version: str


class CalculatorResponse(BaseModel):
    """Response model for calculator operations."""

    operation: str
    a: float
    b: float
    result: float


@app.get("/health", response_model=HealthResponse)
def health_check():
    """Health check endpoint.

    Returns:
        HealthResponse: Status and version of the application
    """
    return {"status": "ok", "version": "1.0.0"}


@app.get("/")
def root():
    """Root endpoint.

    Returns:
        dict: Welcome message
    """
    return {"message": "¡Bienvenido a la Práctica CI/CD!"}


@app.post("/add", response_model=CalculatorResponse)
def add_numbers(request: CalculatorRequest):
    """Add two numbers.

    Args:
        request: CalculatorRequest with a and b

    Returns:
        CalculatorResponse: Operation details and result
    """
    result = add(request.a, request.b)
    return {
        "operation": "add",
        "a": request.a,
        "b": request.b,
        "result": result
    }


@app.post("/subtract", response_model=CalculatorResponse)
def subtract_numbers(request: CalculatorRequest):
    """Subtract two numbers.

    Args:
        request: CalculatorRequest with a and b

    Returns:
        CalculatorResponse: Operation details and result
    """
    result = subtract(request.a, request.b)
    return {
        "operation": "subtract",
        "a": request.a,
        "b": request.b,
        "result": result
    }


@app.post("/multiply", response_model=CalculatorResponse)
def multiply_numbers(request: CalculatorRequest):
    """Multiply two numbers.

    Args:
        request: CalculatorRequest with a and b

    Returns:
        CalculatorResponse: Operation details and result
    """
    result = multiply(request.a, request.b)
    return {
        "operation": "multiply",
        "a": request.a,
        "b": request.b,
        "result": result
    }


@app.post("/divide", response_model=CalculatorResponse,
          responses={400: {"description": "Cannot divide by zero"}})
def divide_numbers(request: CalculatorRequest):
    """Divide two numbers.

    Args:
        request: CalculatorRequest with a and b

    Returns:
        CalculatorResponse: Operation details and result

    Raises:
        HTTPException: If b is zero
    """
    try:
        result = divide(request.a, request.b)
        return {
            "operation": "divide",
            "a": request.a,
            "b": request.b,
            "result": result
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
