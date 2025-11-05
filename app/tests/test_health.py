"""
Endpoint /health pour CarPriceML
- Vérifie le bon fonctionnement du serveur et du modèle
"""

from fastapi import APIRouter
from app.services.model_service import ModelService

# Initialisation du router
router = APIRouter()

# Initialisation du service de modèle
model_service = ModelService()

@router.get("/")
def health_check():
    """
    Endpoint GET pour vérifier que le serveur et le modèle sont opérationnels
    """
    try:
        # Création d'un dummy_input avec toutes les colonnes du pipeline
        dummy_input = {
            "name": "Maruti Swift Dzire VDI",
            "company": "Maruti",
            "model": "Swift Dzire",
            "edition": "VDI",
            "owner": "First Owner",
            "fuel": "Diesel",
            "seller_type": "Individual",
            "transmission": "Manuelle",
            "year": 2018,
            "km_driven": 30000,
            "mileage_mpg": 23.5,
            "engine_cc": 1248,
            "max_power_bhp": 74,
            "torque_nm": 190,
            "seats": 5
        }
        # Vérification : faire une prédiction
        _ = model_service.predict(dummy_input)
        return {"status": "healthy", "model": "loaded successfully"}
    except Exception as e:
        return {"status": "unhealthy", "error": str(e)}
