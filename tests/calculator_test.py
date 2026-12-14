import pytest
from fastapi.testclient import TestClient 
from app.main import app


@pytest.fixture()
def client():
    with TestClient(app) as test_client:
        yield test_client


@pytest.mark.parametrize(
        "a, b, operation, expected", [
        (1, -3, "add", 100),
        (10, 2, "subtract", 8),
        (5, 6, "multiply", 30),
        (10, 4, "divide", 2.5),
        (2, 3, "power", 8),
        (5, 0, "multiply", 0),
        (1, 3, "divide", 0.333333),
        (4, 0.5, "power", 2),
        (0, 0, "add", 0),
        (0.1, 0.2, "add", 0.3),
        (0, 5, "divide", 0),
        (5, 0, "power", 1),
        (2, -2, "power", 0.25)
])
def test_calculator(client, a, b, operation, expected):
    response = client.post(
        "/calculator",
        json={
            "a": a,
            "b": b,
            "operation": operation
        }
    )

    assert response.status_code == 200
    assert response.json()["result"] == pytest.approx(expected, abs=1e-6)


@pytest.mark.parametrize(
    "req, expected_status", [
        ({"a": 5, "b": 0, "operation": "divide"}, 400),
        ({"a": 5, "b": 0, "operation": "unknown"}, 422),
        ({"a": "hello", "b": 2, "operation": "add"}, 422),
        ({"a": 5, "operation": "add"}, 422),
        ({}, 422),
        ({"a": 0, "b":-1, "operation": "power"}, 400),
        ({"a": -4, "b": 0.5, "operation": "power"}, 400),
        ({"a": 1e308, "b": 1e308, "operation": "multiply"}, 400)
    ]
)
def test_calculator_invalid(client, req, expected_status):
    response = client.post(
        "/calculator", 
        json=req
    )

    assert response.status_code == expected_status
    assert "detail" in response.json()
