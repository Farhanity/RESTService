from fastapi import FastAPI
from app.routers import calculator

app = FastAPI(title="MathService")

app.include_router(calculator.router)
