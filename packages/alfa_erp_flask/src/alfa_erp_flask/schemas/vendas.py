"""
Schemas Pydantic para Vendas (Flask)
"""
from datetime import datetime
from typing import Optional, List

from pydantic import BaseModel, Field


class ItemVendaBase(BaseModel):
    """Base schema para itens de venda"""
    id_produto: int = Field(..., gt=0)
    quantidade: int = Field(..., gt=0)
    preco_unitario: float = Field(..., gt=0)
    desconto_item: Optional[float] = Field(0, ge=0)
    numero_serie: Optional[str] = None


class ItemVendaCreate(ItemVendaBase):
    """Schema para criar item de venda"""
    pass


class ItemVendaResponse(ItemVendaBase):
    """Schema para resposta de item de venda"""
    id_item_venda: int
    id_venda: int
    subtotal: float

    class Config:
        from_attributes = True


class VendaBase(BaseModel):
    """Base schema com campos comuns de venda"""
    numero_venda: str = Field(..., min_length=1, max_length=50)
    id_cliente: int = Field(..., gt=0)
    id_vendedor: int = Field(..., gt=0)
    desconto: Optional[float] = Field(0, ge=0)
    observacoes: Optional[str] = None
    data_entrega: Optional[str] = None  # ISO format YYYY-MM-DD


class VendaCreate(VendaBase):
    """Schema para criar venda"""
    itens: List[ItemVendaCreate] = Field(..., min_items=1)
    
    # Validação customizada
    class Config:
        json_schema_extra = {
            "example": {
                "numero_venda": "V001",
                "id_cliente": 1,
                "id_vendedor": 1,
                "desconto": 0,
                "observacoes": "Venda normal",
                "itens": [
                    {
                        "id_produto": 1,
                        "quantidade": 2,
                        "preco_unitario": 3500.00,
                        "desconto_item": 0,
                    }
                ],
            }
        }


class VendaUpdate(BaseModel):
    """Schema para atualizar venda"""
    desconto: Optional[float] = None
    observacoes: Optional[str] = None
    status_venda: Optional[str] = None  # RASCUNHO, CONFIRMADA, CANCELADA, DEVOLVIDA
    data_entrega: Optional[str] = None


class VendaResponse(VendaBase):
    """Schema para resposta de venda completa"""
    id_venda: int
    data_venda: datetime
    status_venda: str
    subtotal: float
    total_venda: float
    valor_comissao: Optional[float] = None
    itens: List[ItemVendaResponse] = []
    data_atualizacao: datetime

    class Config:
        from_attributes = True


class VendaListResponse(BaseModel):
    """Schema para listagem simplificada de vendas"""
    id_venda: int
    numero_venda: str
    id_cliente: int
    id_vendedor: int
    data_venda: datetime
    status_venda: str
    total_venda: float
    valor_comissao: Optional[float] = None

    class Config:
        from_attributes = True


class VendaComissaoResponse(BaseModel):
    """Schema para resposta de comissão de venda"""
    id_venda: int
    numero_venda: str
    total_venda: float
    comissao_percentual: float
    valor_comissao: float
    data_venda: datetime

    class Config:
        from_attributes = True
