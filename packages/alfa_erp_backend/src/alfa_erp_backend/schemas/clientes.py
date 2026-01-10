"""
Schema de validação para Clientes.
"""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, EmailStr, Field


class ClienteBase(BaseModel):
    """Base de dados de Cliente."""

    nome: str = Field(..., min_length=3, max_length=255)
    email: EmailStr
    telefone: Optional[str] = None
    tipo: str = Field(default="PJ", pattern="^(PF|PJ)$")
    cpf_cnpj: str = Field(..., min_length=11)
    inscricao_estadual: Optional[str] = None
    endereco: str
    numero: str
    complemento: Optional[str] = None
    bairro: str
    cidade: str
    estado: str = Field(..., min_length=2, max_length=2)
    cep: str
    limite_credito: float = Field(default=0.0, ge=0)
    dias_pagamento: int = Field(default=30, ge=1)
    ativo: bool = True


class ClienteCreate(ClienteBase):
    """Dados para criar Cliente."""

    codigo: str = Field(..., min_length=1, max_length=20)


class ClienteUpdate(BaseModel):
    """Dados para atualizar Cliente."""

    nome: Optional[str] = None
    email: Optional[EmailStr] = None
    telefone: Optional[str] = None
    limite_credito: Optional[float] = None
    ativo: Optional[bool] = None


class ClienteResponse(ClienteBase):
    """Cliente para retornar ao cliente."""

    id: int
    codigo: str
    credito_disponivel: float
    criado_em: datetime
    atualizado_em: datetime

    class Config:
        from_attributes = True
