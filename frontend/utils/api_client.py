
"""
Client pour communiquer avec l'API FastAPI depuis Streamlit
- Envoi des données de la voiture
- Récupération du prix estimé
"""

import os
import requests
from app.core.config import API_HOST, API_PORT

# Construction de l'URL de l'API
API_URL = os.getenv("API_URL", f"http://{API_HOST}:{API_PORT}/predict/")

def get_prediction(car_data: dict) -> float:
    """
    Envoie les caractéristiques d'une voiture à l'API FastAPI
    et récupère le prix estimé
    :param car_data: dict avec les features de la voiture
    :return: float, prix estimé
    """
    try:
        response = requests.post(API_URL, json=car_data)
        response.raise_for_status()  # Lève une exception si status_code != 200
        data = response.json()
        return data["predicted_price"]
    except requests.exceptions.RequestException as e:
        raise RuntimeError(f"Erreur lors de la requête API : {str(e)}")
    except KeyError:
        raise RuntimeError("La réponse de l'API est invalide ou ne contient pas 'predicted_price'")
