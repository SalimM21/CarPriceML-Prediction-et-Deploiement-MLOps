"""
Prétraitement des données pour CarPriceML
- Nettoyage des valeurs manquantes
- Encodage des variables catégorielles
- Standardisation des variables numériques
- Préparation pour l'entraînement ML
"""

import pandas as pd
import numpy as np
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
import joblib

def load_data(filepath: str) -> pd.DataFrame:
    """Charge le dataset CSV"""
    df = pd.read_csv(filepath)
    return df

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Nettoyage simple des données"""
    # Suppression des doublons
    df = df.drop_duplicates()
    
    # Suppression des lignes avec target manquante
    if 'selling_price' in df.columns:
        df = df.dropna(subset=['selling_price'])
    
    # Remplissage des valeurs numériques manquantes par la médiane
    num_cols = df.select_dtypes(include=['int64', 'float64']).columns
    for col in num_cols:
        df[col] = df[col].fillna(df[col].median())
    
    # Remplissage des valeurs catégorielles manquantes par 'unknown'
    cat_cols = df.select_dtypes(include=['object']).columns
    for col in cat_cols:
        df[col] = df[col].fillna('unknown')
    
    return df

def create_preprocessing_pipeline(df: pd.DataFrame) -> ColumnTransformer:
    """Crée un pipeline de transformation pour le ML"""
    numeric_features = df.select_dtypes(include=['int64','float64']).columns.tolist()
    if 'selling_price' in numeric_features:
        numeric_features.remove('selling_price')  # Retirer la target
    
    categorical_features = df.select_dtypes(include=['object']).columns.tolist()
    
    preprocessor = ColumnTransformer(
        transformers=[
            ('num', StandardScaler(), numeric_features),
            ('cat', OneHotEncoder(handle_unknown='ignore'), categorical_features)
        ]
    )
    
    return preprocessor, numeric_features, categorical_features

def preprocess_and_split(df: pd.DataFrame, target: str = 'selling_price', test_size: float = 0.3, random_state: int = 42):
    """Pipeline complet de prétraitement + split train/test"""
    X = df.drop(columns=[target])
    y = df[target]
    
    preprocessor, numeric_features, categorical_features = create_preprocessing_pipeline(df)
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=test_size, random_state=random_state)
    
    return X_train, X_test, y_train, y_test, preprocessor, numeric_features, categorical_features

def save_preprocessor(preprocessor, filepath: str = 'models/preprocessor.joblib'):
    """Sauvegarde le préprocesseur"""
    joblib.dump(preprocessor, filepath)
    print(f"Préprocesseur sauvegardé dans {filepath}")

def load_preprocessor(filepath: str = 'models/preprocessor.joblib'):
    """Charge le préprocesseur"""
    return joblib.load(filepath)

if __name__ == "__main__":
    # Exemple d'utilisation
    df = load_data('CarPriceML-Prediction-et-Deploiement-MLOps/data/raw/cars_dataset.csv')
    df_clean = clean_data(df)
    X_train, X_test, y_train, y_test, preprocessor, num_features, cat_features = preprocess_and_split(df_clean)
    save_preprocessor(preprocessor)
