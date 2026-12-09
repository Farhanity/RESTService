from fastapi import FastAPI
from app.routers import calculator
from app.routers import statistics

app = FastAPI(title="MathService")

app.include_router(calculator.router)
app.include_router(statistics.router)
