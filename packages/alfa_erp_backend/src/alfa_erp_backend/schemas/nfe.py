"""
Schemas placeholder para o módulo NFe.
"""

from datetime import datetime

from pydantic import BaseModel


class NFeBase(BaseModel):
    chave: str
    numero: str
    valor: float = 0.0


class NFeCreate(NFeBase):
    pass


class NFeResponse(NFeBase):
    id: int
    criado_em: datetime

    class Config:
        from_attributes = True
