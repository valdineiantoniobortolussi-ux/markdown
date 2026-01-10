"""
Configuração de banco de dados e sessão.
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

from .config import settings

# Base para models
Base = declarative_base()

# Criar engine
engine = create_engine(
    settings.DATABASE_URL,
    echo=settings.DEBUG,
    connect_args={"check_same_thread": False} if "sqlite" in settings.DATABASE_URL else {}
)

# Session factory
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


def get_db():
    """Dependência para obter sessão do banco."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def criar_tabelas():
    """Criar todas as tabelas."""
    Base.metadata.create_all(bind=engine)


if __name__ == "__main__":
    criar_tabelas()
    print("✅ Tabelas criadas com sucesso!")
