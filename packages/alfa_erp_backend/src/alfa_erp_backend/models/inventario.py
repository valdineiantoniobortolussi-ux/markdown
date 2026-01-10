"""
Modelo placeholder para Inventário.
"""

from datetime import datetime

from sqlalchemy import Column, DateTime, Float, Integer, String

from ..database import Base


class Inventario(Base):
    __tablename__ = "inventario"

    id = Column(Integer, primary_key=True, index=True)
    referencia = Column(String(100), nullable=False)
    quantidade = Column(Float, default=0.0)
    criado_em = Column(DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<Inventario {self.referencia}: {self.quantidade}>"
