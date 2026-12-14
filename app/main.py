from fastapi import FastAPI
from app.routers import calculator, statistics, healthcheck

app = FastAPI(title="MathService")

app.include_router(calculator.router)
app.include_router(statistics.router)
app.include_router(healthcheck.router)

