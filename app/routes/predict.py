
from fastapi import APIRouter, HTTPException
from app.services.schema import CarFeatures
from app.services.model_service import predict_price

router = APIRouter()

@router.post('/predict')
def predict(features: CarFeatures):
    try:
        price = predict_price(features)
        return {'predicted_price': price}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
