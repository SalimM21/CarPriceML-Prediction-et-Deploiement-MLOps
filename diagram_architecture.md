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
