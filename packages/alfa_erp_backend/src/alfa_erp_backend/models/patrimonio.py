"""
Modelo placeholder para Patrimônio.
"""

from datetime import datetime

from sqlalchemy import Column, DateTime, Float, Integer, String

from ..database import Base


class Patrimonio(Base):
    __tablename__ = "patrimonio"

    id = Column(Integer, primary_key=True, index=True)
    codigo = Column(String(50), unique=True, nullable=False)
    descricao = Column(String(255), nullable=True)
    valor = Column(Float, default=0.0)
    criado_em = Column(DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<Patrimonio {self.codigo}>"
