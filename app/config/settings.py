from functools import lru_cache
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # --------------------------------------------------
    # App
    # --------------------------------------------------
    APP_NAME: str = "Enterprise Strategy Engine"
    ENVIRONMENT: str = "dev"
    DEBUG: bool = True

    # --------------------------------------------------
    # Server
    # --------------------------------------------------
    HOST: str = "0.0.0.0"
    PORT: int = 8000

    # --------------------------------------------------
    # Database
    # --------------------------------------------------
    DATABASE_URL: str          # loaded from .env
    DB_ECHO: bool = False

    # --------------------------------------------------
    # Strategy
    # --------------------------------------------------
    MAX_CONCURRENT_STRATEGIES: int = 5
    STRATEGY_TICK_INTERVAL_SEC: int = 2

    # --------------------------------------------------
    # Logging
    # --------------------------------------------------
    LOG_LEVEL: str = "INFO"

    # --------------------------------------------------
    # Market
    # --------------------------------------------------
    MARKET_MODE: str = "SIMULATOR"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


@lru_cache()
def get_settings() -> Settings:
    return Settings()