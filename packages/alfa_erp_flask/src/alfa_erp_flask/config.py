"""
Configuração do Alfa ERP Flask
"""
import os
from datetime import timedelta

class Config:
    """Configuração base"""
    # SQLAlchemy
    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL",
        "sqlite:///alfa_erp_flask.db"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ENGINE_OPTIONS = {
        "echo": os.getenv("SQL_ECHO", "false").lower() == "true",
    }

    # Aplicação
    DEBUG = os.getenv("FLASK_DEBUG", "false").lower() == "true"
    TESTING = False
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key-change-in-production")

    # API
    JSON_SORT_KEYS = False
    JSONIFY_PRETTYPRINT_REGULAR = True

    # CORS
    CORS_ORIGINS = os.getenv("CORS_ORIGINS", "http://localhost:3000").split(",")


class DevelopmentConfig(Config):
    """Configuração de desenvolvimento"""
    DEBUG = True
    TESTING = False


class TestingConfig(Config):
    """Configuração de testes"""
    TESTING = True
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"
    SECRET_KEY = "test-secret-key"


class ProductionConfig(Config):
    """Configuração de produção"""
    DEBUG = False
    TESTING = False


def get_config():
    """Retorna configuração ativa baseada em FLASK_ENV"""
    env = os.getenv("FLASK_ENV", "development").lower()
    if env == "testing":
        return TestingConfig
    elif env == "production":
        return ProductionConfig
    return DevelopmentConfig
