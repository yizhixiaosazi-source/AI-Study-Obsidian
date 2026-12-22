from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_valid_measurement():
    response = client.post("/measurements", json={"device_id": "DEV001", "value": 10.02})
    assert response.status_code == 200
    assert response.json() == {
        "message": "检测数据接收成功",
        "data": {"device_id": "DEV001", "value": 10.02, "unit": "mm"}
    }
    # 默认宽松模式允许数字字符串
    response = client.post("/measurements", json={"device_id": "DEV001", "value": "10.02"})
    assert response.status_code == 200
    assert response.json()["data"]["value"] == 10.02

def test_invalid_measurement():
    response = client.post("/measurements", json={"device_id": "DEV001", "value": "abc"})
    assert response.status_code == 422

def test_missing_value():
    response = client.post("/measurements", json={"device_id": "DEV001"})
    assert response.status_code == 422
