
"""
Service pour gérer le modèle ML dans CarPriceML
- Chargement du modèle sauvegardé (RandomForestRegressor)
- Prédictions à partir d'un dictionnaire de caractéristiques
"""

import joblib
import pandas as pd
from app.core.config import MODEL_PATH, PREPROCESSOR_PATH, NUMERIC_FEATURES, CATEGORICAL_FEATURES
from app.core.logger import logger
import os

class ModelService:
    def __init__(self):
        """
        Initialise le service en chargeant le modèle et le préprocesseur
        """
        if not os.path.exists(MODEL_PATH):
            raise FileNotFoundError(f"Modèle introuvable à {MODEL_PATH}")
        
        self.model = joblib.load(MODEL_PATH)
        logger.info(f"Modèle chargé depuis {MODEL_PATH}")

        # Préprocesseur optionnel si séparé
        if os.path.exists(PREPROCESSOR_PATH):
            self.preprocessor = joblib.load(PREPROCESSOR_PATH)
            logger.info(f"Préprocesseur chargé depuis {PREPROCESSOR_PATH}")
        else:
            self.preprocessor = None

    def predict(self, input_data: dict):
        """
        Prédit le prix d'une voiture à partir des caractéristiques
        :param input_data: dict contenant les features
        :return: float, prix estimé
        """
        try:
            # Conversion en DataFrame
            df = pd.DataFrame([input_data])
            
            # Optionnel : vérification des colonnes numériques et catégorielles
            for col in NUMERIC_FEATURES + CATEGORICAL_FEATURES:
                if col not in df.columns:
                    raise ValueError(f"Feature manquante : {col}")
            
            # Prédiction
            predicted_price = self.model.predict(df)[0]
            logger.debug(f"Prédiction réalisée pour {input_data}: {predicted_price}")
            return predicted_price
        except Exception as e:
            logger.error(f"Erreur lors de la prédiction: {str(e)}")
            raise
