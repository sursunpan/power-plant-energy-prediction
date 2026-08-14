from fastapi.testclient import TestClient

from api.main import app


client = TestClient(app)


def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_predict():
    response = client.post(
        "/predict",
        json={
            "AT": 20.5,
            "V": 50.2,
            "AP": 1015.3,
            "RH": 70.1,
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert "predicted_power_output" in data
    assert isinstance(data["predicted_power_output"], float)


def test_predict_invalid_input():
    response = client.post(
        "/predict",
        json={
            "AT": "hello",
            "V": 50.2,
            "AP": 1015.3,
            "RH": 70.1,
        },
    )

    assert response.status_code == 422