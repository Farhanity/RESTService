import pytest
from app.main import app
from fastapi.testclient import TestClient
import statistics as sts

client = TestClient(app)

@pytest.mark.parametrize(
    argnames='data',
    argvalues=[
        [1,2,3,4,5],
        [5],
        [-1, 2, -3, 4, 100, -1000],
        list(range(1, 101)),
        [-100, 0, 100]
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



