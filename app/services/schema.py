# app/services/schema.py

"""
Modèles Pydantic pour la validation des requêtes et réponses
- Garantit la cohérence des données envoyées à l'API
"""

from pydantic import BaseModel, Field
from typing import Literal

class CarFeatures(BaseModel):
    """
    Modèle pour les caractéristiques d'une voiture
    """
    brand: str = Field(..., example="Toyota", description="Marque du véhicule")
    model: str = Field(..., example="Corolla", description="Modèle du véhicule")
    year: int = Field(..., ge=1900, le=2025, example=2020, description="Année de fabrication")
    mileage: float = Field(..., ge=0, example=15000, description="Kilométrage du véhicule")
    engine_power: float = Field(..., ge=0, example=120, description="Puissance moteur en chevaux")
    fuel_type: Literal["Essence", "Diesel", "Hybride", "Electrique"] = Field(..., example="Essence")
    transmission: Literal["Manuelle", "Automatique"] = Field(..., example="Manuelle")

class PredictionResponse(BaseModel):
    """
    Modèle pour la réponse de prédiction
    """
    predicted_price: float = Field(..., example=150000.0, description="Prix estimé du véhicule en MAD")
