from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from app.core.config import settings


# Base class for all database models
class Base(DeclarativeBase):
    pass


# Create database engine
engine = create_engine(
    settings.DATABASE_URL,
    echo=True
)


# Create database sessions
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)