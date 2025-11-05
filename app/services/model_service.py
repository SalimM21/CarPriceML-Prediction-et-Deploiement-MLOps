import joblib
import pandas as pd
import os
from app.services.schema import NUMERIC_FEATURES, CATEGORICAL_FEATURES
from app.core.config import MODEL_PATH
from app.core.logger import logger

class ModelService:
    def __init__(self):
        if not os.path.exists(MODEL_PATH):
            raise FileNotFoundError(f"Modèle introuvable à {MODEL_PATH}")
        self.model = joblib.load(MODEL_PATH)
        logger.info(f"Modèle chargé depuis {MODEL_PATH}")

        # Colonnes attendues par le modèle
        if hasattr(self.model, "feature_names_in_"):
            self.feature_columns = list(self.model.feature_names_in_)
        else:
            self.feature_columns = NUMERIC_FEATURES + CATEGORICAL_FEATURES

    def predict(self, input_data: dict) -> float:
        try:
            # Construire DataFrame avec toutes les colonnes attendues
            df = pd.DataFrame([{
                col: input_data.get(col, 0 if col in NUMERIC_FEATURES else "Unknown")
                for col in self.feature_columns
            }])

            # Typage correct
            for col in NUMERIC_FEATURES:
                df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0)
            for col in CATEGORICAL_FEATURES:
                df[col] = df[col].astype(str)

            predicted_price = self.model.predict(df)[0]
            logger.debug(f"Prédiction réalisée pour {input_data}: {predicted_price}")
            return float(predicted_price)

        except Exception as e:
            logger.error(f"Erreur lors de la prédiction: {str(e)}")
            raise ValueError(f"Erreur lors de la prédiction : {str(e)}")
