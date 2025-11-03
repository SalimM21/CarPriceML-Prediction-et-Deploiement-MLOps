
from pydantic import BaseModel

class CarFeatures(BaseModel):
    brand: str | None = None
    model: str | None = None
    year: int
    mileage: int
    engine_power: float | None = 0.0
    fuel: str | None = None
    transmission: str | None = None
