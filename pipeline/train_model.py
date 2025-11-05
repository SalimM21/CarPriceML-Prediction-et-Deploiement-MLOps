
"""
Entraînement du modèle RandomForest pour CarPriceML
- Utilise le préprocesseur du pipeline preprocessing.py
- Entraîne le modèle sur les données nettoyées
- Évalue le modèle (RMSE, MAE, R²)
- Sauvegarde le pipeline complet et les métadonnées
"""

import pandas as pd
import joblib
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
from sklearn.pipeline import Pipeline
from preprocessing import load_data, clean_data, preprocess_and_split, save_preprocessor

def train_and_save_model(data_path='data/raw/cars_dataset.csv'
                         , model_path='models/rf_model.joblib', metadata_path='models/model_metadata.json'):
    # 1️⃣ Chargement et nettoyage des données
    df = load_data(data_path)
    df_clean = clean_data(df)

    # 2️⃣ Prétraitement et split
    X_train, X_test, y_train, y_test, preprocessor, num_features, cat_features = preprocess_and_split(df_clean)

    # 3️⃣ Création du pipeline complet
    pipeline = Pipeline(steps=[
        ('preprocessor', preprocessor),
        ('regressor', RandomForestRegressor(n_estimators=100, random_state=42))
    ])

    # 4️⃣ Entraînement
    print("Entraînement du modèle...")
    pipeline.fit(X_train, y_train)

    # 5️⃣ Évaluation
    y_pred = pipeline.predict(X_test)
    rmse = mean_squared_error(y_test, y_pred, squared=False)
    mae = mean_absolute_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)

    print(f"RMSE: {rmse:.2f}")
    print(f"MAE: {mae:.2f}")
    print(f"R²: {r2:.2f}")

    # 6️⃣ Sauvegarde du pipeline complet
    joblib.dump(pipeline, model_path)
    print(f"Pipeline complet sauvegardé dans {model_path}")

    # 7️⃣ Sauvegarde des métadonnées
    import json
    metadata = {
        'model': 'RandomForestRegressor',
        'n_estimators': 100,
        'features_numeric': num_features,
        'features_categorical': cat_features,
        'rmse': rmse,
        'mae': mae,
        'r2': r2
    }
    with open(metadata_path, 'w') as f:
        json.dump(metadata, f, indent=4)
    print(f"Métadonnées sauvegardées dans {metadata_path}")

    # 8️⃣ Sauvegarde du préprocesseur
    save_preprocessor(preprocessor)

if __name__ == "__main__":
    train_and_save_model()
