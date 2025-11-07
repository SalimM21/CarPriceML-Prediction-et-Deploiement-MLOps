import os
import requests

# URL du backend dans Docker Compose
API_URL = os.getenv("API_URL", "http://backend:8000")  # 'backend' = nom du service dans docker-compose

def get_prediction(car_data: dict) -> float:
    """
    Envoie les données de la voiture à l'API FastAPI et retourne le prix estimé.
    """
    payload = {
        "name": f"{car_data.get('brand', '')} {car_data.get('model', '')}".strip(),
        "company": car_data.get("brand", "Unknown"),
        "model": car_data.get("model", "Unknown"),
        "edition": "Standard",
        "owner": "First Owner",
        "fuel": car_data.get("fuel_type", "Essence"),
        "seller_type": "Individual",
        "transmission": car_data.get("transmission", "Manuelle"),
        "year": car_data.get("year", 2020),
        "km_driven": car_data.get("mileage", 0),
        "mileage_mpg": float(car_data.get("mileage", 0)),
        "engine_cc": 1000,
        "max_power_bhp": car_data.get("engine_power", 70),
        "torque_nm": 100,
        "seats": 5
    }

    response = requests.post(f"{API_URL}/predict/", json=payload)
    response.raise_for_status()  # déclenche une exception si code != 200
    data = response.json()
    return data["predicted_price"]
