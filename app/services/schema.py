from pydantic import BaseModel, Field
from typing import Literal, Optional

# Colonnes numériques et catégorielles utilisées par le modèle
NUMERIC_FEATURES = [
    "year", "km_driven", "mileage_mpg", "engine_cc",
    "max_power_bhp", "torque_nm", "seats"
]
CATEGORICAL_FEATURES = [
    "name", "company", "model", "edition", "owner",
    "fuel", "seller_type", "transmission"
]

class CarFeatures(BaseModel):
    name: Optional[str] = None
    company: Optional[str] = None
    model: str
    edition: Optional[str] = None
    owner: Optional[str] = None
    fuel: Optional[Literal["Essence", "Diesel", "Hybride", "Electrique"]] = None
    seller_type: Optional[str] = None
    transmission: Optional[Literal["Manuelle", "Automatique"]] = None

    year: Optional[int] = None
    km_driven: Optional[int] = None
    mileage_mpg: Optional[float] = None
    engine_cc: Optional[int] = None
    max_power_bhp: Optional[float] = None
    torque_nm: Optional[float] = None
    seats: Optional[int] = None

    brand: Optional[str] = None
    engine_power: Optional[float] = None
    fuel_type: Optional[str] = None
    mileage: Optional[float] = None

    def to_ml_dict(self):
        """Convertit en dict avec toutes les colonnes nécessaires au modèle"""
        return {
            "name": self.name or f"{self.brand} {self.model}" if self.brand else self.model,
            "company": self.company or self.brand or "Unknown",
            "model": self.model,
            "edition": self.edition or "Standard",
            "owner": self.owner or "First Owner",
            "fuel": self.fuel or self.fuel_type or "Essence",
            "seller_type": self.seller_type or "Individual",
            "transmission": self.transmission or "Manuelle",
            "year": self.year or 2020,
            "km_driven": self.km_driven or int(self.mileage or 0),
            "mileage_mpg": self.mileage_mpg or float(self.mileage or 0),
            "engine_cc": self.engine_cc or 1000,
            "max_power_bhp": self.max_power_bhp or self.engine_power or 70,
            "torque_nm": self.torque_nm or 100,
            "seats": self.seats or 5
        }

class PredictionResponse(BaseModel):
    predicted_price: float
