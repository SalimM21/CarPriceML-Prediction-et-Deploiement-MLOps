
import os, requests
API_URL = os.getenv('API_URL', 'http://localhost:8000')

def get_prediction(payload):
    res = requests.post(f"{API_URL}/predict", json=payload, timeout=10)
    res.raise_for_status()
    return res.json().get('predicted_price')
