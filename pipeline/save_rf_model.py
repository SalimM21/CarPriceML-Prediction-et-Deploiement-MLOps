
"""
Entraînement et sauvegarde du modèle RandomForest pour CarPriceML
- Chargement des données prétraitées
- Entraînement d'un RandomForestRegressor
- Sauvegarde du pipeline complet dans models/rf_model.joblib
"""

import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.pipeline import Pipeline
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
import joblib
from preprocessing import load_data, clean_data, preprocess_and_split, save_preprocessor

# 1️⃣ Chargement et nettoyage des données
df = load_data('data/raw/cars_dataset.csv')
df_clean = clean_data(df)

# 2️⃣ Prétraitement et split
X_train, X_test, y_train, y_test, preprocessor, num_features, cat_features = preprocess_and_split(df_clean)

# 3️⃣ Création du pipeline complet
pipeline = Pipeline(steps=[
    ('preprocessor', preprocessor),
    ('regressor', RandomForestRegressor(n_estimators=100, random_state=42))
])

# 4️⃣ Entraînement
pipeline.fit(X_train, y_train)

# 5️⃣ Évaluation rapide
y_pred = pipeline.predict(X_test)
rmse = mean_squared_error(y_test, y_pred, squared=False)
mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)
print(f"Évaluation modèle : RMSE={rmse:.2f}, MAE={mae:.2f}, R²={r2:.2f}")

# 6️⃣ Sauvegarde du modèle
joblib.dump(pipeline, 'models/rf_model.joblib')
print("Modèle RandomForest sauvegardé dans models/rf_model.joblib")

# 7️⃣ Sauvegarde du préprocesseur
save_preprocessor(preprocessor)
