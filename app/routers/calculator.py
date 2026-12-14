from math import isfinite
from typing import Literal

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, FiniteFloat


class CalculatorRequest(BaseModel):
    a: FiniteFloat
    b: FiniteFloat
    operation: Literal[
        "add", "subtract", "multiply", "divide", "power"
        ]


class CalculatorResponse(BaseModel):
    result: float


router = APIRouter(tags=["Calculator"])


@router.post("/calculator", response_model=CalculatorResponse)
def calculator(request: CalculatorRequest):
    a = request.a
    b = request.b
    operation = request.operation

    if operation == "add":
        result = a + b

    elif operation == "subtract":
        result = a - b

    elif operation == "multiply":
        result = a * b

    elif operation == "divide":
        if b == 0:
            raise HTTPException(
                status_code=400,
                detail="Division by zero"
            )
        result = a / b

    elif operation == "power":
        try:
            result = a ** b
        except (ZeroDivisionError, OverflowError) as err:
            raise HTTPException(
                status_code=400,
                detail="Invalid power operation"
            ) from err
        if isinstance(result, complex):
            raise HTTPException(
                status_code=400,
                detail="Complex numbers are not supported"
            )

    if not isfinite(result):
        raise HTTPException(
            status_code=400,
            detail="Result is not finite"
        )
    
    return {"result": result}
    