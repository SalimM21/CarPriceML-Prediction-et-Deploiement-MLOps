import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

# Exemple de données de voiture pour le test
sample_car = {
    "brand": "Toyota",
    "model": "Corolla",
    "year": 2018,
    "mileage": 50000,
    "fuel": "Essence",
    "transmission": "Manuelle",
    "power": 110
}

def test_health_endpoint():
    """
    Vérifie que l'endpoint /health répond correctement
    """
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_predict_endpoint():
    """
    Vérifie que l'endpoint /predict renvoie une prédiction valide
    """
    response = client.post("/predict", json=sample_car)
    assert response.status_code == 200
    data = response.json()
    assert "predicted_price" in data
    assert isinstance(data["predicted_price"], float)
    assert data["predicted_price"] > 0
