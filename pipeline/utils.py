
"""
Fonctions utilitaires pour CarPriceML
- Split train/test
- Sauvegarde et chargement de modèles ou objets avec joblib
- Fonctions génériques réutilisables pour le pipeline
"""

import joblib
from sklearn.model_selection import train_test_split
import os

def split_data(X, y, test_size=0.3, random_state=42):
    """
    Sépare les données en train et test
    """
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=test_size, random_state=random_state)
    return X_train, X_test, y_train, y_test

def save_object(obj, filepath):
    """
    Sauvegarde un objet Python (modèle, préprocesseur, pipeline) avec joblib
    """
    dir_name = os.path.dirname(filepath)
    if dir_name and not os.path.exists(dir_name):
        os.makedirs(dir_name)
    joblib.dump(obj, filepath)
    print(f"Objet sauvegardé dans {filepath}")

def load_object(filepath):
    """
    Charge un objet Python sauvegardé avec joblib
    """
    obj = joblib.load(filepath)
    print(f"Objet chargé depuis {filepath}")
    return obj

def ensure_dir_exists(path):
    """
    Crée un dossier s'il n'existe pas
    """
    if not os.path.exists(path):
        os.makedirs(path)
        print(f"Dossier créé : {path}")

if __name__ == "__main__":
    # Exemple d'utilisation
    from sklearn.datasets import load_diabetes
    from sklearn.linear_model import LinearRegression

    # Exemple de split
    X, y = load_diabetes(return_X_y=True)
    X_train, X_test, y_train, y_test = split_data(X, y)

    # Exemple de sauvegarde et chargement
    model = LinearRegression()
    save_object(model, "models/example_model.joblib")
    loaded_model = load_object("models/example_model.joblib")
