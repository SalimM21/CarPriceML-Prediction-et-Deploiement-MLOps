
"""
Évaluation du modèle RandomForest pour CarPriceML
- Charge le modèle sauvegardé
- Charge un jeu de test
- Calcule RMSE, MAE, R²
- Affiche les résultats et les sauvegarde éventuellement
"""

import pandas as pd
import joblib
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
from preprocessing import load_data, clean_data, preprocess_and_split

def evaluate_model(model_path='models/rf_model.joblib', data_path='data/raw/cars_dataset.csv'):
    # 1️⃣ Chargement et nettoyage des données
    df = load_data(data_path)
    df_clean = clean_data(df)

    # 2️⃣ Prétraitement et split
    X_train, X_test, y_train, y_test, preprocessor, num_features, cat_features = preprocess_and_split(df_clean)

    # 3️⃣ Chargement du modèle sauvegardé
    model = joblib.load(model_path)
    print(f"Modèle chargé depuis {model_path}")

    # 4️⃣ Prédictions sur le jeu de test
    y_pred = model.predict(X_test)

    # 5️⃣ Calcul des métriques
    rmse = mean_squared_error(y_test, y_pred, squared=False)
    mae = mean_absolute_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)

    # 6️⃣ Affichage des résultats
    print("=== Évaluation du modèle ===")
    print(f"RMSE: {rmse:.2f}")
    print(f"MAE: {mae:.2f}")
    print(f"R²: {r2:.2f}")

    # 7️⃣ Optionnel : sauvegarde des métriques dans un fichier
    import json
    metrics = {
        'rmse': rmse,
        'mae': mae,
        'r2': r2
    }
    metrics_path = 'models/evaluation_metrics.json'
    with open(metrics_path, 'w') as f:
        json.dump(metrics, f, indent=4)
    print(f"Métriques sauvegardées dans {metrics_path}")

    return rmse, mae, r2

if __name__ == "__main__":
    evaluate_model()
