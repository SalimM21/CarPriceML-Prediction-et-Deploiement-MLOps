from fastapi import APIRouter, HTTPException
from app.services.schema import CarFeatures, PredictionResponse
from app.services.model_service import ModelService

router = APIRouter()
model_service = ModelService()

@router.post("/", response_model=PredictionResponse)
def predict_price(features: CarFeatures):
    try:
        # Transformer le Pydantic en dict compatible modèle
        input_data = features.to_ml_dict()
        predicted_price = model_service.predict(input_data)
        return {"predicted_price": round(predicted_price, 2)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur lors de la prédiction : {str(e)}")
