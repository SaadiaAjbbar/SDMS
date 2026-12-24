from fastapi import FastAPI
from sqlalchemy import text
from app.modules.zones.router import router as zone_router
from app.modules.clients.router import router as client_router
from app.modules.destinataires.router import router as destinataire_router
from app.modules.livreurs.router import router as livreur_router
# Charger tous SQLAlchemy models
import app.models

from app.core.database import engine

from app.modules.zones.router import router as zone_router
from app.modules.colis.router import router as colis_router
from app.modules.historique.router import router as historique_router

app = FastAPI(
    title="Smart Delivery Management System",
    description="API for managing deliveries and parcels",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to SmartLogi SDMS API"
    }


@app.get("/db-check")
def check_database():

    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))

    return {
        "message": "Database connected successfully",
        "result": result.scalar()
    }

from app.core.logging_config import setup_logging

setup_logging()
# Zones routes
app.include_router(zone_router)
app.include_router(client_router)
app.include_router(destinataire_router)
app.include_router(livreur_router)
app.include_router(colis_router)
app.include_router(historique_router)