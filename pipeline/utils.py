
import joblib, pandas as pd
from pathlib import Path

def load_data(path='data/processed/cars_clean.csv'):
    p = Path(path)
    if not p.exists():
        return pd.DataFrame()
    return pd.read_csv(p)

def save_model(model, path='models/rf_model.joblib'):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, path)

def load_model(path='models/rf_model.joblib'):
    return joblib.load(path)
