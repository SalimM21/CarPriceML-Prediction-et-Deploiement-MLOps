
import os
BASE_DIR = os.getenv('BASE_DIR', '.')
MODEL_PATH = os.getenv('MODEL_PATH', 'models/rf_model.joblib')
API_PORT = int(os.getenv('API_PORT', '8000'))
