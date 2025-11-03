
from app.core.config import MODEL_PATH
from pipeline.utils import load_model
from app.services.schema import CarFeatures

def predict_price(features: CarFeatures):
    model = load_model(MODEL_PATH)
    # Minimal inference: expect features to be dict-like
    data = [features.year, features.mileage, features.engine_power]
    # model expects 2D array-like
    pred = model.predict([data])
    return float(pred[0])
