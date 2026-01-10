"""
Schemas placeholder para o módulo Inventário.
"""

from datetime import datetime

from pydantic import BaseModel


class InventarioBase(BaseModel):
    referencia: str
    quantidade: float = 0.0


class InventarioCreate(InventarioBase):
    pass


class InventarioResponse(InventarioBase):
    id: int
    criado_em: datetime

    class Config:
        from_attributes = True
