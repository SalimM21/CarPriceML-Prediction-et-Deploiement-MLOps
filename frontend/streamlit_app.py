
"""
Interface utilisateur Streamlit pour CarPriceML
- Formulaire pour saisir les caractéristiques d'une voiture
- Affichage du prix estimé en temps réel via l'API FastAPI
"""

import streamlit as st
import requests
from frontend.utils.api_client import get_prediction

# Titre de l'application
st.title("💻 Estimation du Prix des Voitures d'Occasion")

# Sidebar pour configuration rapide
st.sidebar.header("Paramètres de la voiture")
brand = st.sidebar.selectbox("Marque", ["Toyota", "Honda", "Ford", "BMW", "Mercedes"])
model = st.sidebar.text_input("Modèle", "Corolla")
year = st.sidebar.slider("Année de fabrication", 1990, 2025, 2020)
mileage = st.sidebar.number_input("Kilométrage (km)", min_value=0, value=15000)
engine_power = st.sidebar.number_input("Puissance moteur (ch)", min_value=0, value=120)
fuel_type = st.sidebar.selectbox("Carburant", ["Essence", "Diesel", "Hybride", "Electrique"])
transmission = st.sidebar.selectbox("Transmission", ["Manuelle", "Automatique"])

# Bouton pour prédiction
if st.button("🔮 Estimer le prix"):
    car_data = {
        "brand": brand,
        "model": model,
        "year": year,
        "mileage": mileage,
        "engine_power": engine_power,
        "fuel_type": fuel_type,
        "transmission": transmission
    }

    try:
        predicted_price = get_prediction(car_data)
        st.success(f"💰 Prix estimé : {predicted_price:,.2f} MAD")
    except Exception as e:
        st.error(f"Erreur lors de la prédiction : {str(e)}")
