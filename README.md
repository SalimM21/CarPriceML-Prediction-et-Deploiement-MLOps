# 🚗 CarPriceML – Prédiction et Déploiement (MLOps)

## 📘 Description du projet
**CarPriceML** est une plateforme de prédiction du prix des voitures d’occasion intégrant un pipeline complet **MLOps**.  
Elle couvre l’ensemble du cycle de vie machine learning : de la collecte de données à la mise en production, en passant par le monitoring et la traçabilité.

---

## 🧱 Architecture globale
```mermaid
flowchart TB
    subgraph DATA["📊 Données"]
        A1["CSV brut (data/raw)"]
        A2["Nettoyage & prétraitement (pipeline/preprocessing.py)"]
        A3["Données transformées (data/processed)"]
    end

    subgraph MODEL["🧠 Modèle ML"]
        B1["RandomForestRegressor"]
        B2["Évaluation (RMSE, MAE, R²)"]
        B3["Sauvegarde modèle (models/rf_model.joblib)"]
    end

    subgraph API["⚙️ API FastAPI"]
        C1["main.py (FastAPI app)"]
        C2["/predict endpoint"]
        C3["/health endpoint"]
    end

    subgraph FRONTEND["💻 Interface Streamlit"]
        D1["streamlit_app.py"]
        D2["Formulaire utilisateur"]
        D3["Affichage du prix prédit"]
    end

    subgraph DEPLOY["🐳 Docker Compose"]
        E1["Dockerfile.backend"]
        E2["Dockerfile.frontend"]
        E3["docker-compose.yml"]
    end

    A1 --> A2 --> A3 --> B1 --> B2 --> B3
    B3 --> C2
    C2 --> D3
    D1 --> C2
    C1 -->|API_URL| D1
    E1 --> C1
    E2 --> D1
```
---

## ⚙️ Structure du projet

```
CarPriceML/
│
├── data/                     # Données brutes et transformées
│   ├── raw/
│   ├── processed/
│   └── models/
│
├── notebooks/                # Notebooks EDA, entraînement et tests
│   ├── 01_eda.ipynb
│   ├── 02_preprocessing.ipynb
│   └── 03_model_training.ipynb
│
├── src/
│   ├── ingestion/            # Scripts d’ingestion et extraction de données
│   ├── preprocessing/        # Nettoyage et feature engineering
│   ├── training/             # Entraînement et suivi MLflow
│   ├── api/                  # Application FastAPI (inférence en ligne)
│   ├── monitoring/           # Scripts de suivi Prometheus / Evidently
│   └── utils/                # Fonctions partagées
│
├── deployment/
│   ├── Dockerfile
│   ├── docker-compose.yml
│   ├── k8s/                  # Manifestes Kubernetes
│   └── mlflow_registry.yaml
│
├── tests/                    # Tests unitaires et d’intégration
│
├── requirements.txt
├── Makefile
├── config.yaml
└── README.md
```

---

## ♻️ Vue logique 
```mermaid
flowchart TB
    %% ========================
    %% Vue logique du projet CarPriceML
    %% ========================

    %% --- Sources de données ---
    DATA["📊 Sources de données"]
    RAW["CSV brut / API / Base de données"]
    DATA --> RAW

    %% --- Prétraitement et pipeline ---
    PIPELINE["🔄 Pipeline de prétraitement"]
    RAW --> PIPELINE
    PIPELINE --> TRANSFORMED["Données transformées (features)"]

    %% --- Modélisation ML ---
    MODEL["🧠 Modèle ML"]
    TRANSFORMED --> MODEL
    MODEL --> EVAL["Évaluation (RMSE, MAE, R²)"]
    MODEL --> SAVED["Modèle sauvegardé (rf_model.joblib)"]

    %% --- API de prédiction ---
    API["⚙️ API FastAPI"]
    SAVED --> API
    API --> PRED["Endpoint /predict"]
    API --> HEALTH["Endpoint /health"]

    %% --- Frontend / Interface utilisateur ---
    FRONTEND["💻 Interface Streamlit"]
    PRED --> FRONTEND
    FRONTEND --> FORM["Formulaire utilisateur"]
    FRONTEND --> DISPLAY["Affichage prix prédit"]

    %% --- Déploiement ---
    DEPLOY["🐳 Docker Compose"]
    DEPLOY --> API
    DEPLOY --> FRONTEND

    %% --- Monitoring & Observabilité (optionnel) ---
    MONITOR["📊 Monitoring & Observabilité"]
    API --> MONITOR
    FRONTEND --> MONITOR

```

---

## 🧪 Installation et exécution

### 🔧 1. Créer un environnement virtuel
```bash
python -m venv venv
source venv/bin/activate   # (Windows: venv\Scripts\activate)
pip install -r requirements.txt
```

### 🚀 2. Lancer le projet
```bash
make run
```
ou manuellement :
```bash
python src/api/main.py
```

### 🧠 3. Suivre les expérimentations MLflow
```bash
mlflow ui --port 5000
```

---

## 📊 Suivi et Monitoring
- **Prometheus** : métriques système et API  
- **Grafana** : visualisation temps réel  
- **EvidentlyAI** : détection de dérive des données  
- **Slack/Mail Alerts** : alertes automatiques

---

## 🔐 Conformité & Sécurité
- Anonymisation des données sensibles (GDPR)
- Journaux d’audit centralisés
- Nettoyage périodique automatisé

---

## 👥 Auteurs
**Salim Majide** – Ingénieur Big Data & Cloud Computing  
Projet CarPriceML © 2025  
