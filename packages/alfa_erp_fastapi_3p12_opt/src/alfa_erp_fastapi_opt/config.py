"""
Configuração do Alfa ERP FastAPI Otimizado
"""
import os
from functools import lru_cache

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Configurações da aplicação"""
    # Aplicação
    app_title: str = "Alfa ERP Backend (FastAPI Otimizado)"
    app_version: str = "0.1.0a1"
    debug: bool = os.getenv("DEBUG", "false").lower() == "true"

    # Database
    database_url: str = os.getenv(
        "DATABASE_URL",
        "sqlite:///./alfa_erp_fastapi_opt.db"
    )
    echo_sql: bool = os.getenv("ECHO_SQL", "false").lower() == "true"

    # API
    cors_origins: list[str] = [
        "http://localhost",
        "http://localhost:3000",
        "http://localhost:8000",
        "http://localhost:5000",
    ]
    api_prefix: str = "/api/v1"

    class Config:
        env_file = ".env"
        case_sensitive = False


@lru_cache
def get_settings() -> Settings:
    """Retorna settings (cached)"""
    return Settings()
