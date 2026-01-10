"""
Configurações do Alfa ERP Backend.
"""

import os

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Configurações da aplicação."""

    # Database
    DATABASE_URL: str = os.getenv(
        "DATABASE_URL",
        "sqlite:///./alfa_erp.db"
    )

    # API
    API_VERSION: str = "v1"
    API_TITLE: str = "Alfa ERP Backend API"
    API_DESCRIPTION: str = "Sistema modular de gestão empresarial com 32 módulos"
    API_VERSION_NUM: str = "0.1.0a1"

    # Debug
    DEBUG: bool = os.getenv("DEBUG", "True") == "True"

    # Security
    SECRET_KEY: str = os.getenv(
        "SECRET_KEY",
        "sua-chave-secreta-aqui-mude-em-producao-09012026"
    )
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    # CORS
    CORS_ORIGINS: list = ["*"]
    CORS_ALLOW_CREDENTIALS: bool = True
    CORS_ALLOW_METHODS: list = ["*"]
    CORS_ALLOW_HEADERS: list = ["*"]

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
