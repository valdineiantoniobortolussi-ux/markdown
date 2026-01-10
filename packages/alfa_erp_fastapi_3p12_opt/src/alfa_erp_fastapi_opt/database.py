"""
Database setup para Alfa ERP FastAPI
"""
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

from alfa_erp_fastapi_opt.config import get_settings

settings = get_settings()

engine = create_engine(
    settings.database_url,
    echo=settings.echo_sql,
    connect_args={"check_same_thread": False} if "sqlite" in settings.database_url else {}
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db():
    """Dependency para obter sessão database"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def criar_tabelas():
    """Criar todas as tabelas"""
    Base.metadata.create_all(bind=engine)
