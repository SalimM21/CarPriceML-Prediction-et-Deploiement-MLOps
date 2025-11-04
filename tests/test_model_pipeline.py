# tests/test_model_pipeline.py

import pytest
import joblib
import os
import numpy as np
from pipeline.preprocessing import preprocess_input

# Chemin vers le modèle sauvegardé
MODEL_PATH = os.path.join("models", "rf_model.joblib")

# Exemple de données d'entrée cohérentes avec le modèle
sample_car = {
    "brand": "Toyota",
    "model": "Corolla",
    "year": 2018,
    "mileage": 50000,
    "fuel": "Essence",
    "transmission": "Manuelle",
    "power": 110
}

def test_model_file_exists():
    """
    Vérifie que le fichier du modèle existe
    """
    assert os.path.exists(MODEL_PATH), f"Le fichier {MODEL_PATH} est introuvable."

def test_model_prediction_shape():
    """
    Vérifie que le modèle peut prédire et retourne une seule valeur
    """
    model = joblib.load(MODEL_PATH)
    processed_input = preprocess_input(sample_car)  # Assure que les features sont transformées
    prediction = model.predict(processed_input)
    assert isinstance(prediction, np.ndarray), "La sortie doit être un np.ndarray"
    assert prediction.shape[0] == 1, "La sortie doit contenir une seule prédiction"

def test_model_prediction_positive():
    """
    Vérifie que la prédiction du modèle est positive (prix > 0)
    """
    model = joblib.load(MODEL_PATH)
    processed_input = preprocess_input(sample_car)
    prediction = model.predict(processed_input)
    assert prediction[0] > 0, "Le prix prédit doit être positif"
