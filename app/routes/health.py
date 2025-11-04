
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
        # Vérification rapide : prédiction dummy avec valeurs plausibles
        dummy_input = {
            "brand": "Toyota",
            "model": "Corolla",
            "year": 2020,
            "mileage": 15000,
            "engine_power": 120,
            "fuel_type": "Essence",
            "transmission": "Manuelle"
        }
        _ = model_service.predict(dummy_input)
        return {"status": "healthy", "model": "loaded successfully"}
    except Exception as e:
        return {"status": "unhealthy", "error": str(e)}
