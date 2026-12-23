from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_valid_value():

    response = client.post(
        "/measurements",
        json={
            "device_id": "DEV001",
            "value": 10.02
        }
    )

    assert response.status_code == 200

def test_invalid_value():

    response = client.post(
        "/measurements",
        json={
            "device_id": "DEV001",
            "value": 120
        }
    )

    assert response.status_code == 422

def test_boundary_values():

    for value in [0, 100]:

        response = client.post(
            "/measurements",
            json={
                "device_id": "DEV001",
                "value": value
            }
        )

        assert response.status_code == 200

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
