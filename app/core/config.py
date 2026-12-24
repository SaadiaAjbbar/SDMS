from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache

class Settings(BaseSettings):

    APP_NAME: str=""
    DB_DRIVER: str=""
    DB_USER: str=""
    DB_PASSWORD: str=""
    DB_HOST: str=""
    DB_PORT: int=0
    DB_NAME: str=""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
    )

@lru_cache()
def get_settings():
    return Settings()