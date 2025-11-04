
"""
Endpoint /predict pour CarPriceML
- Reçoit les caractéristiques d'une voiture via POST
- Renvoie le prix estimé par le modèle ML
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.services.model_service import ModelService

# Initialisation du router
router = APIRouter()

# Modèle Pydantic pour la validation de la requête
class CarFeatures(BaseModel):
    brand: str
    model: str
    year: int
    mileage: float
    engine_power: float
    fuel_type: str
    transmission: str

# Initialisation du service de modèle
model_service = ModelService()

@router.post("/")
def predict_price(features: CarFeatures):
    """
    Endpoint POST pour prédire le prix d'une voiture
    """
    try:
        # Conversion de l'objet Pydantic en dictionnaire
        input_data = features.dict()
        
        # Prédiction
        predicted_price = model_service.predict(input_data)
        
        return {"predicted_price": round(predicted_price, 2)}
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur lors de la prédiction : {str(e)}")
