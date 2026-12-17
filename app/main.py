from fastapi import FastAPI
from sqlalchemy import text

from app.core.database import engine

app = FastAPI(
    title="Smart Delivery Management System"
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