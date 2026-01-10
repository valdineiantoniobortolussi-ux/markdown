"""
Modelo placeholder para o módulo Gôndolas.
"""

from datetime import datetime

from sqlalchemy import Column, DateTime, Integer, String

from ..database import Base


class Gondola(Base):
    __tablename__ = "gondolas"

    id = Column(Integer, primary_key=True, index=True)
    codigo = Column(String(50), unique=True, nullable=False)
    descricao = Column(String(255), nullable=True)
    criado_em = Column(DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<Gondola {self.codigo}>"
