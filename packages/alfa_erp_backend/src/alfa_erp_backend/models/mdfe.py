"""
Modelo placeholder para MDF-e.
"""

from datetime import datetime

from sqlalchemy import Column, DateTime, Float, Integer, String

from ..database import Base


class MDFE(Base):
    __tablename__ = "mdfe"

    id = Column(Integer, primary_key=True, index=True)
    chave = Column(String(100), unique=True, nullable=False)
    numero = Column(String(50), nullable=False)
    valor = Column(Float, default=0.0)
    criado_em = Column(DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<MDFE {self.numero}: {self.valor}>"
