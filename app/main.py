from fastapi import FastAPI
from prometheus_fastapi_instrumentator import Instrumentator

from app.routers import calculator, healthcheck, statistics

app = FastAPI(title="MathService")
Instrumentator(
    excluded_handlers=["/metrics", "/docs", "/openapi.json", "/redoc"]
).instrument(app).expose(app)

app.include_router(calculator.router)
app.include_router(statistics.router)
app.include_router(healthcheck.router)


@app.get("/")
def entry():
    return {"Greeting": "Hello, World! Welcome to MathService"}
