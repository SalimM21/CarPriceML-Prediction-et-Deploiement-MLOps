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
    "name": "Maruti Swift Dzire VDI",
    "company": "Maruti",
    "model": "Swift Dzire",
    "edition": "VDI",
    "owner": "First Owner",
    "fuel": "Diesel",
    "seller_type": "Individual",
    "transmission": "Manual",
    "year": 2018,
    "km_driven": 30000,
    "mileage_mpg": 23.5,
    "engine_cc": 1248,
    "max_power_bhp": 74,
    "torque_nm": 190,
    "seats": 5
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
    invalid_features.pop("year")  # Suppression d'une feature obligatoire

    response = client.post("/predict/", json=invalid_features)
    assert response.status_code == 422  # Erreur de validation Pydantic
