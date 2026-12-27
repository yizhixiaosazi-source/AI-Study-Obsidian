import pytest
from fastapi.testclient import TestClient

from main import app

client = TestClient(app)

@pytest.mark.parametrize(
    "value, expected",
    [
        (9.94, False),
        (9.95, True),
        (10.02, True),
        (10.05, True),
        (10.08, False)
    ]
)
def test_measurement(value, expected):

    response = client.post(
        "/measurements",
        json={
            "device_id": "DEV001",
            "value": value
        }
    )

    assert response.status_code == 200

    result = response.json()

    assert result["qualified"] == expected
    assert result["value"] == value
    assert result["result"] == (
        "合格" if expected else "不合格"
    )

@pytest.mark.parametrize(
    "value",
    [-1, 101, "abc"]
)
def test_invalid_value(value):

    response = client.post(
        "/measurements",
        json={
            "device_id": "DEV001",
            "value": value
        }
    )

    assert response.status_code == 422

def test_invalid_unit():

    response = client.post(
        "/measurements",
        json={
            "device_id": "DEV001",
            "value": 10.02,
            "unit": "cm"
        }
    )

    assert response.status_code == 422
