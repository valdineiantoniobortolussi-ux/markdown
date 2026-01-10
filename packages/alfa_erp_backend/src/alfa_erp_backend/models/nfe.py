"""
Modelo placeholder para o módulo NFe.
"""

from datetime import datetime

from sqlalchemy import Column, DateTime, Float, Integer, String

from ..database import Base


class NFe(Base):
    __tablename__ = "nfe"

    id = Column(Integer, primary_key=True, index=True)
    chave = Column(String(100), unique=True, nullable=False)
    numero = Column(String(50), nullable=False)
    valor = Column(Float, default=0.0)
    criado_em = Column(DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<NFe {self.numero}: {self.valor}>"
