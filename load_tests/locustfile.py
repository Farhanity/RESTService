import math
import os
import random
import statistics
from http import HTTPStatus

from locust import HttpUser, between, task


class MathServiceUser(HttpUser):
    wait_time = between(0, 0) if os.getenv("LOAD_MODE") == "stress" else between(1, 2)

    @task(3)
    def calculator(self):
        a = random.randint(-100, 100)
        b = random.randint(1, 100)

        operation, expected = random.choice(
            [
                ("add", a + b),
                ("subtract", a - b),
                ("multiply", a * b),
                ("divide", a / b),
                ("power", a**2),
            ]
        )

        if operation == "power":
            b = 2

        with self.client.post(
            "/calculator",
            json={
                "a": a,
                "b": b,
                "operation": operation,
            },
            catch_response=True,
            timeout=10,
        ) as response:
            if response.status_code != HTTPStatus.OK:
                response.failure("Unexpected HTTP status")
                return

            try:
                result = response.json()["result"]

                if not math.isclose(
                    result,
                    expected,
                    rel_tol=1e-9,
                    abs_tol=1e-9,
                ):
                    response.failure("Incorrect calculation")

            except (ValueError, KeyError, TypeError):
                response.failure("Invalid response")

    @task(1)
    def calculate_statistics(self):
        data = [random.randint(-1000, 1000) for _ in range(random.randint(1, 100))]

        expected = {
            "minimum": min(data),
            "maximum": max(data),
            "median": statistics.median(data),
            "mean": statistics.mean(data),
            "std": statistics.pstdev(data),
        }

        with self.client.post(
            "/calculate/statistics",
            json={"data": data},
            catch_response=True,
            timeout=10,
        ) as response:
            if response.status_code != HTTPStatus.OK:
                response.failure("Unexpected HTTP status")
                return

            try:
                result = response.json()

                for key, value in expected.items():
                    if not math.isclose(
                        result[key],
                        value,
                        rel_tol=1e-9,
                        abs_tol=1e-9,
                    ):
                        response.failure(f"Incorrect {key}")
                        return

            except (ValueError, KeyError, TypeError):
                response.failure("Invalid response")
