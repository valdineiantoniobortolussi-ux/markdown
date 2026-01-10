"""
Schemas placeholder para o módulo Vendas.
"""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class VendaBase(BaseModel):
    numero: str = Field(..., min_length=1)
    cliente_id: int
    valor_total: float = 0.0
    status: str = "criada"


class VendaCreate(VendaBase):
    pass


class VendaUpdate(BaseModel):
    status: Optional[str] = None
    valor_total: Optional[float] = None


class VendaResponse(VendaBase):
    id: int
    criado_em: datetime
    atualizado_em: datetime

    class Config:
        from_attributes = True
