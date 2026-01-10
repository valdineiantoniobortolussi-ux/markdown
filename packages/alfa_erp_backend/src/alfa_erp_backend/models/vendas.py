"""
Modelo placeholder para o módulo Vendas.
"""

from datetime import datetime

from sqlalchemy import Column, DateTime, Float, Integer, String

from ..database import Base


class Venda(Base):
    """Modelo de Venda (placeholder)."""
    __tablename__ = "vendas"

    id = Column(Integer, primary_key=True, index=True)
    numero = Column(String(50), unique=True, index=True, nullable=False)
    cliente_id = Column(Integer, nullable=False)
    valor_total = Column(Float, default=0.0)
    status = Column(String(50), default="criada")
    criado_em = Column(DateTime, default=datetime.utcnow)
    atualizado_em = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f"<Venda {self.numero}: {self.valor_total}>"
