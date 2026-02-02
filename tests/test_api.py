from fastapi.testclient import TestClient
from backend.api.app import app

client = TestClient(app)

def test_predict():
    payload = {
        "area": 1200,
        "bedrooms": 3,
        "bathrooms": 2,
        "age": 5,
        "location": "City Center",
        "property_type": "Apartment"
    }

    response = client.post("/api/v1/predict", json=payload)
    assert response.status_code == 200
    assert "predicted_price" in response.json()
