
import pytest
import joblib
import os
from fastapi.testclient import TestClient
from app.main import app
from pipeline.preprocessing import preprocess_input

# Chemin vers le modèle sauvegardé
MODEL_PATH = os.path.join("models", "rf_model.joblib")

@pytest.fixture(scope="session")
def client():
    """
    Fixture pour créer un TestClient FastAPI pour tous les tests
    """
    return TestClient(app)

@pytest.fixture(scope="session")
def model():
    """
    Fixture pour charger le modèle ML une seule fois pour tous les tests
    """
    assert os.path.exists(MODEL_PATH), f"Le fichier {MODEL_PATH} est introuvable."
    return joblib.load(MODEL_PATH)

@pytest.fixture
def sample_car():
    """
    Fixture pour fournir un exemple de voiture
    """
    return {
        "brand": "Toyota",
        "model": "Corolla",
        "year": 2018,
        "mileage": 50000,
        "fuel": "Essence",
        "transmission": "Manuelle",
        "power": 110
    }

@pytest.fixture
def processed_sample(sample_car):
    """
    Fixture pour fournir les données prétraitées pour le modèle
    """
    return preprocess_input(sample_car)
