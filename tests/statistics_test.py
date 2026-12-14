import statistics as sts

import numpy as np
import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

@pytest.mark.parametrize(
    argnames='data',
    argvalues=[
        [1,2,3,4,5],
        [5],
        [-1, 2, -3, 4, 100, -1000],
        list(range(1, 101)),
        [-100, 0, 100],
        [5,5,5,5,5],
        [1.00003, 1.0001, -1, 0.0435436, -4,67676767, 1/3, np.pi],
        [np.exp(100), np.log(0.00002)],
        [1e100, -1e100]
    ]
)
def test_statistics(data):
    response = client.post(
        '/calculate/statistics',
        json={'data': data}
    )

    mx = max(data)
    mn = min(data)
    med = sts.median(data)
    mean = sts.mean(data)
    std = sts.pstdev(data)

    assert response.status_code == 200
    assert response.json() ==  pytest.approx({
        'minimum': mn,
        'maximum': mx,
        'median': med,
        'mean': mean,
        'std': std
    })

@pytest.mark.parametrize(
        argnames='data',
        argvalues=[
            [],
            list(range(101)),
            ['data', 100],
            ['inf'],
            ['nan'],
            4267,
            [None],
            None,
            [3e100]
        ]
)
def test_statistics_invalid_data(data):
    response = client.post(
        '/calculate/statistics',
        json={'data': data}
    )

    assert response.status_code == 422




