"""
Pronostics IA - Coupe du Monde 2026
Backend FastAPI - Point d'entrée principal
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os

from app.routes import teams, predictions, stats
from app.database.connection import engine, Base

# Création de l'application
app = FastAPI(
    title="Pronostics IA - Coupe du Monde 2026",
    description="API de prédiction des résultats de la Coupe du Monde 2026 par Machine Learning",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# Configuration CORS
origins = os.getenv("CORS_ORIGINS", "http://localhost:3000").split(",")
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Inclusion des routes
app.include_router(teams.router, prefix="/api/teams", tags=["Équipes"])
app.include_router(predictions.router, prefix="/api/predictions", tags=["Prédictions"])
app.include_router(stats.router, prefix="/api/stats", tags=["Statistiques"])


@app.on_event("startup")
async def startup():
    """Initialisation au démarrage."""
    Base.metadata.create_all(bind=engine)


@app.get("/api/health", tags=["Santé"])
async def health_check():
    """Vérification de l'état de l'API."""
    return {
        "status": "healthy",
        "version": "1.0.0",
        "service": "worldcup-ia-api"
    }
