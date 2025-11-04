# Monitoring

Prometheus + Grafana configuration.

# CarPriceML 🚗💻

## Description
CarPriceML est une plateforme complète de prédiction du prix des voitures d'occasion.  
Elle inclut :  

- Prétraitement et entraînement d'un modèle de machine learning (`RandomForestRegressor`)  
- API FastAPI pour servir les prédictions  
- Interface Streamlit pour estimer facilement le prix via le web  
- Dockerisation complète pour un déploiement simple  
- (Bonus) Monitoring Prometheus & Grafana pour superviser la performance du backend  

Ce projet met en œuvre un pipeline MLOps complet pour garantir la fiabilité et la maintenance continue du modèle en production.

---

## Fonctionnalités

- 💾 Chargement et nettoyage des données brutes  
- 📊 Analyse exploratoire avec visualisations  
- 🧠 Entraînement et évaluation du modèle ML  
- ⚡ API FastAPI avec endpoints `/predict` et `/health`  
- 💻 Interface Streamlit pour interagir avec le modèle  
- 🐳 Conteneurisation avec Docker Compose (backend + frontend)  
- 📈 Monitoring en temps réel (optionnel) avec Prometheus/Grafana  

---

## Technologies utilisées

- **Python 3.11** : langage principal  
- **Pandas, NumPy, Scikit-learn** : traitement et modélisation des données  
- **FastAPI** : API pour servir les prédictions  
- **Streamlit** : interface utilisateur web  
- **Docker & Docker Compose** : conteneurisation backend + frontend  
- **Joblib** : sérialisation du modèle  
- **Prometheus & Grafana** : monitoring du backend (optionnel)  
- **Pytest** : tests unitaires et intégration  

---

## Installation & Exécution

1. Cloner le dépôt :

```bash
git clone https://github.com/votre-utilisateur/CarPriceML.git
cd CarPriceML
```

2. Créer un environnement virtuel et installer les dépendances :

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
pip install -r requirements.txt
```

3. Définir les variables d’environnement dans .env :
```ini
API_HOST=localhost
API_PORT=8000
API_URL=http://localhost:8000/predict/

```
4. Lancer les conteneurs Docker (backend + frontend) :
```bash
docker-compose up --build

```
5. Accéder à l’application Streamlit :
```arduino
http://localhost:8501

```
6. Accéder à la documentation FastAPI :
```bash
http://localhost:8000/docs

```

---
## tests unitaires

Lancer les tests unitaires et d’intégration avec Pytest :
```bash
pytest
```

---
## Bonus : Monitoring
- Prometheus : http://localhost:9090
- Grafana : http://localhost:3000 (importer grafana_dashboard.json)