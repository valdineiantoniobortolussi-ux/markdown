"""
Modelo placeholder para o módulo NFS-e.
"""

from datetime import datetime

from sqlalchemy import Column, DateTime, Float, Integer, String

from ..database import Base


class NFSe(Base):
    __tablename__ = "nfse"

    id = Column(Integer, primary_key=True, index=True)
    numero = Column(String(50), nullable=False)
    prestador = Column(String(255), nullable=False)
    tomador = Column(String(255), nullable=False)
    valor = Column(Float, default=0.0)
    criado_em = Column(DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<NFSe {self.numero}: {self.valor}>"
