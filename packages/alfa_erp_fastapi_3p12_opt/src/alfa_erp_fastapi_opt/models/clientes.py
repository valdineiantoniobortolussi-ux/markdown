"""
Model Cliente para Alfa ERP FastAPI
"""
from datetime import datetime

from sqlalchemy import Boolean, DateTime, Float, Integer, String, UniqueConstraint, Index
from sqlalchemy.orm import Mapped, mapped_column

from alfa_erp_fastapi_opt.database import Base


class Cliente(Base):
    """Modelo de Cliente no ERP"""
    __tablename__ = "clientes"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    codigo: Mapped[str] = mapped_column(String(20), unique=True, nullable=False, index=True)
    nome: Mapped[str] = mapped_column(String(255), nullable=False)
    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False, index=True)
    telefone: Mapped[str | None] = mapped_column(String(20), nullable=True)
    tipo: Mapped[str | None] = mapped_column(String(20), nullable=True)  # PJ, PF
    cpf_cnpj: Mapped[str] = mapped_column(String(20), unique=True, nullable=False)
    inscricao_estadual: Mapped[str | None] = mapped_column(String(20), nullable=True)
    endereco: Mapped[str] = mapped_column(String(255), nullable=False)
    numero: Mapped[str] = mapped_column(String(10), nullable=False)
    complemento: Mapped[str | None] = mapped_column(String(255), nullable=True)
    bairro: Mapped[str] = mapped_column(String(100), nullable=False)
    cidade: Mapped[str] = mapped_column(String(100), nullable=False)
    estado: Mapped[str] = mapped_column(String(2), nullable=False)
    cep: Mapped[str] = mapped_column(String(10), nullable=False)
    limite_credito: Mapped[float | None] = mapped_column(Float, nullable=True, default=0.0)
    dias_pagamento: Mapped[int | None] = mapped_column(Integer, nullable=True, default=30)
    vendedor_id: Mapped[int | None] = mapped_column(Integer, nullable=True)
    ativo: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
    credito_disponivel: Mapped[float | None] = mapped_column(Float, nullable=True)
    criado_em: Mapped[datetime] = mapped_column(
        DateTime, nullable=False, default=datetime.utcnow, index=True
    )
    atualizado_em: Mapped[datetime] = mapped_column(
        DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow
    )

    __table_args__ = (
        Index("ix_clientes_criado_em", "criado_em"),
    )
