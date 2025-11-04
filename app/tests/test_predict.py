
"""
Tests unitaires pour l'endpoint /predict
- Vérifie la validité des prédictions
- Utilise TestClient de FastAPI
"""

import pytest
from fastapi.testclient import TestClient
from app.main import app

# Création du client de test
client = TestClient(app)

# Exemple de données valides pour le test
valid_car_features = {
    "brand": "Toyota",
    "model": "Corolla",
    "year": 2020,
    "mileage": 15000,
    "engine_power": 120,
    "fuel_type": "Essence",
    "transmission": "Manuelle"
}

def test_predict_status_code():
    """
    Vérifie que l'endpoint /predict renvoie le code 200 pour des données valides
    """
    response = client.post("/predict/", json=valid_car_features)
    assert response.status_code == 200

def test_predict_response_structure():
    """
    Vérifie que la réponse contient la clé predicted_price et que c'est un float
    """
    response = client.post("/predict/", json=valid_car_features)
    data = response.json()
    assert "predicted_price" in data
    assert isinstance(data["predicted_price"], float)

def test_predict_invalid_input():
    """
    Vérifie que l'endpoint renvoie une erreur pour des données invalides
    """
    invalid_features = valid_car_features.copy()
    invalid_features.pop("brand")  # Suppression d'une feature obligatoire

    response = client.post("/predict/", json=invalid_features)
    assert response.status_code == 422  # Erreur de validation Pydantic
