"""
Schemas Pydantic para Clientes (Flask)
"""
from datetime import datetime
from typing import Optional

from pydantic import BaseModel, EmailStr, Field


class ClienteBase(BaseModel):
    """Base schema com campos comuns"""
    codigo: str = Field(..., min_length=1, max_length=20)
    nome: str = Field(..., min_length=3, max_length=255)
    email: EmailStr
    telefone: Optional[str] = None
    tipo: Optional[str] = None  # PJ, PF
    cpf_cnpj: str = Field(..., min_length=11, max_length=20)
    inscricao_estadual: Optional[str] = None
    endereco: str = Field(..., max_length=255)
    numero: str = Field(..., max_length=10)
    complemento: Optional[str] = None
    bairro: str = Field(..., max_length=100)
    cidade: str = Field(..., max_length=100)
    estado: str = Field(..., min_length=2, max_length=2)
    cep: str = Field(..., min_length=8, max_length=10)
    limite_credito: Optional[float] = 0.0
    dias_pagamento: Optional[int] = 30
    vendedor_id: Optional[int] = None
    ativo: Optional[bool] = True


class ClienteCreate(ClienteBase):
    """Schema para criar cliente"""
    pass


class ClienteUpdate(BaseModel):
    """Schema para atualizar cliente"""
    nome: Optional[str] = None
    email: Optional[EmailStr] = None
    telefone: Optional[str] = None
    tipo: Optional[str] = None
    endereco: Optional[str] = None
    numero: Optional[str] = None
    complemento: Optional[str] = None
    bairro: Optional[str] = None
    cidade: Optional[str] = None
    estado: Optional[str] = None
    cep: Optional[str] = None
    limite_credito: Optional[float] = None
    dias_pagamento: Optional[int] = None
    vendedor_id: Optional[int] = None
    ativo: Optional[bool] = None


class ClienteResponse(ClienteBase):
    """Schema para resposta de cliente"""
    id: int
    criado_em: datetime
    atualizado_em: datetime
    credito_disponivel: Optional[float] = None

    class Config:
        from_attributes = True  # Permite ler de objetos ORM
