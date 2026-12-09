from fastapi import APIRouter

router = APIRouter(tags=["Calculator"])


@router.get("/add")
def add(a: float, b: float):
    return {"result": a + b}
