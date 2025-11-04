
"""
Configuration globale pour CarPriceML
- Variables d'environnement
- Constantes pour le backend et le ML
"""

import os
from dotenv import load_dotenv

# Chargement des variables depuis le fichier .env
load_dotenv()

# API / Backend
API_HOST = os.getenv("API_HOST", "0.0.0.0")
API_PORT = int(os.getenv("API_PORT", 8000))
DEBUG = os.getenv("DEBUG", "True").lower() in ["true", "1", "yes"]

# Chemins des fichiers
MODEL_PATH = os.getenv("MODEL_PATH", "models/rf_model.joblib")
PREPROCESSOR_PATH = os.getenv("PREPROCESSOR_PATH", "models/preprocessor.joblib")

# Constantes ML / Feature
NUMERIC_FEATURES = ["year", "mileage", "engine_power"]
CATEGORICAL_FEATURES = ["brand", "model", "fuel_type", "transmission"]

# Paramètres supplémentaires
RANDOM_STATE = int(os.getenv("RANDOM_STATE", 42))
