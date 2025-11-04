"""
Point d'entrée FastAPI pour CarPriceML
- Lancement de l'application API
- Routes : /predict et /health
- Intégration avec modèle sauvegardé et validation des requêtes
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import predict, health

# Création de l'application FastAPI
app = FastAPI(
    title="CarPriceML API",
    description="API pour estimer le prix des voitures d'occasion avec un modèle ML",
    version="1.0.0"
)

# Configuration CORS pour communication avec le frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Pour dev local, en prod préciser le domaine frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Inclusion des routes
app.include_router(predict.router, prefix="/predict", tags=["Prediction"])
app.include_router(health.router, prefix="/health", tags=["Health Check"])

# Point d'entrée pour lancer le serveur
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
