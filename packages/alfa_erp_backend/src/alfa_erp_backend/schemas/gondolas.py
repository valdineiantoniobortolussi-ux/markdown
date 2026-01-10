"""
Schemas placeholder para o módulo Gôndolas.
"""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class GondolaBase(BaseModel):
    codigo: str
    descricao: Optional[str] = None


class GondolaCreate(GondolaBase):
    pass


class GondolaResponse(GondolaBase):
    id: int
    criado_em: datetime

    class Config:
        from_attributes = True
