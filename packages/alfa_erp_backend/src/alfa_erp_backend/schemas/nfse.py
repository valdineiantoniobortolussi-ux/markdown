"""
Schemas placeholder para o módulo NFS-e.
"""

from datetime import datetime

from pydantic import BaseModel


class NFSeBase(BaseModel):
    numero: str
    prestador: str
    tomador: str
    valor: float = 0.0


class NFSeCreate(NFSeBase):
    pass


class NFSeResponse(NFSeBase):
    id: int
    criado_em: datetime

    class Config:
        from_attributes = True
