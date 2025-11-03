
import streamlit as st
from frontend.utils.api_client import get_prediction

st.title("🚗 CarPriceML - Estimation prix voiture")

with st.form('predict_form'):
    brand = st.selectbox('Marque', ['Audi','BMW','Toyota'])
    year = st.number_input('Année', min_value=1980, max_value=2025, value=2018)
    mileage = st.number_input('Kilométrage', min_value=0, max_value=1000000, value=50000)
    engine_power = st.number_input('Puissance (cv)', min_value=0.0, max_value=1000.0, value=100.0)
    submitted = st.form_submit_button('Estimer')

if submitted:
    payload = {
        'brand': brand, 'year': int(year), 'mileage': int(mileage),
        'engine_power': float(engine_power)
    }
    try:
        pred = get_prediction(payload)
        st.success(f'Prix estimé: {pred} MAD')
    except Exception as e:
        st.error(str(e))
