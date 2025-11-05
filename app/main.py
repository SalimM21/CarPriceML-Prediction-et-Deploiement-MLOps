"""
Point d'entrée FastAPI pour CarPriceML
- Lancement de l'application API
- Routes : /predict et /health
- Redirection de / vers /docs
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import RedirectResponse
from app.routes import predict, health

# Création de l'application FastAPI
app = FastAPI(
    title="CarPriceML API",
    description="API pour estimer le prix des voitures d'occasion avec un modèle ML",
    version="1.0.0"
)

# Configuration CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Pour dev local, en prod mettre le domaine frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Redirection racine vers /docs
@app.get("/", include_in_schema=False)
def root():
    return RedirectResponse(url="/docs")

# Inclusion des routes
app.include_router(predict.router, prefix="/predict", tags=["Prediction"])
app.include_router(health.router, prefix="/health", tags=["Health Check"])

# Point d'entrée pour lancer le serveur
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
