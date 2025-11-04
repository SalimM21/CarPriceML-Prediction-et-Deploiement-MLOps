
"""
Tests unitaires pour l'endpoint /health
- Vérifie que le serveur et le modèle sont opérationnels
"""

import pytest
from fastapi.testclient import TestClient
from app.main import app

# Création du client de test
client = TestClient(app)

def test_health_status_code():
    """
    Vérifie que l'endpoint /health renvoie le code 200
    """
    response = client.get("/health/")
    assert response.status_code == 200

def test_health_response_content():
    """
    Vérifie que la réponse contient la clé 'status' et qu'elle vaut 'healthy'
    """
    response = client.get("/health/")
    data = response.json()
    assert "status" in data
    assert data["status"] == "healthy"

def test_health_model_loaded():
    """
    Vérifie que le modèle est chargé correctement
    """
    response = client.get("/health/")
    data = response.json()
    assert "model" in data
    assert data["model"] == "loaded successfully"
