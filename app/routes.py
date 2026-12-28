from fastapi import APIRouter, HTTPException

from app.schemas import CalculationRequest
from app.services.calculator import add, subtract, multiply, divide

router = APIRouter()


@router.post("/calculate")
def calculate(request: CalculationRequest):

    num1 = request.num1
    num2 = request.num2
    operation = request.operation

    if operation == "add":
        result = add(num1, num2)

    elif operation == "subtract":
        result = subtract(num1, num2)

    elif operation == "multiply":
        result = multiply(num1, num2)

    elif operation == "divide":
        try:
            result = divide(num1, num2)
        except ValueError as error:
            raise HTTPException(status_code=400, detail=str(error))

    else:
        raise HTTPException(status_code=400, detail="Invalid operation")

    return {"operation": operation, "num1": num1, "num2": num2, "result": result}
