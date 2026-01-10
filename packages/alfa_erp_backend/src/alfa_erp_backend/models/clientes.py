"""
Modelo de Clientes.
"""

from datetime import datetime

from sqlalchemy import Boolean, Column, DateTime, Float, Integer, String

from ..database import Base


class Cliente(Base):
    """Modelo de Cliente."""

    __tablename__ = "clientes"

    # Identificadores
    id = Column(Integer, primary_key=True, index=True)
    codigo = Column(String(20), unique=True, index=True, nullable=False)

    # Dados Básicos
    nome = Column(String(255), nullable=False)
    email = Column(String(255), unique=True, index=True, nullable=False)
    telefone = Column(String(20), nullable=True)

    # Dados Comerciais
    tipo = Column(String(20), default="PJ")  # PF ou PJ
    cpf_cnpj = Column(String(20), unique=True, nullable=False)
    inscricao_estadual = Column(String(20), nullable=True)

    # Localização
    endereco = Column(String(255), nullable=False)
    numero = Column(String(10), nullable=False)
    complemento = Column(String(255), nullable=True)
    bairro = Column(String(100), nullable=False)
    cidade = Column(String(100), nullable=False)
    estado = Column(String(2), nullable=False)
    cep = Column(String(10), nullable=False)

    # Dados Comerciais Detalhados
    limite_credito = Column(Float, default=0.0)
    dias_pagamento = Column(Integer, default=30)
    vendedor_id = Column(Integer, nullable=True)

    # Controle
    ativo = Column(Boolean, default=True)
    credito_disponivel = Column(Float, default=0.0)

    # Auditoria
    criado_em = Column(DateTime, default=datetime.utcnow)
    atualizado_em = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f"<Cliente {self.codigo}: {self.nome}>"
