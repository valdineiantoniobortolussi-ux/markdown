"""
Schemas Pydantic para Vendas (FastAPI)

Validação de entrada/saída para operações de Venda
"""
from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime, date


class ItemVendaBase(BaseModel):
    """Base para item de venda"""
    id_produto: int = Field(..., gt=0, description="ID do produto")
    quantidade: int = Field(..., gt=0, description="Quantidade solicitada")
    preco_unitario: float = Field(..., gt=0, description="Preço unitário")
    desconto_item: Optional[float] = Field(0, ge=0, description="Desconto do item")
    numero_serie: Optional[str] = Field(None, description="Número de série do produto")


class ItemVendaCreate(ItemVendaBase):
    """Schema para criar item de venda"""
    pass


class ItemVendaResponse(ItemVendaBase):
    """Schema para retornar item de venda"""
    id_item_venda: int
    id_venda: int
    subtotal: float = Field(..., description="Subtotal do item")

    class Config:
        from_attributes = True


class VendaBase(BaseModel):
    """Base para venda"""
    numero_venda: str = Field(..., min_length=1, max_length=50)
    id_cliente: int = Field(..., gt=0)
    id_vendedor: int = Field(..., gt=0)
    desconto: Optional[float] = Field(0, ge=0)
    observacoes: Optional[str] = Field(None, max_length=500)
    data_entrega: Optional[str] = Field(None, description="Data entrega (YYYY-MM-DD)")


class VendaCreate(VendaBase):
    """Schema para criar venda"""
    itens: List[ItemVendaCreate] = Field(..., min_items=1, description="Itens da venda (mínimo 1)")


class VendaUpdate(BaseModel):
    """Schema para atualizar venda"""
    desconto: Optional[float] = Field(None, ge=0)
    observacoes: Optional[str] = Field(None, max_length=500)
    status_venda: Optional[str] = Field(None, description="Status da venda")
    data_entrega: Optional[str] = Field(None, description="Data entrega (YYYY-MM-DD)")

    class Config:
        from_attributes = True


class VendaResponse(VendaBase):
    """Schema para retornar venda com todos os detalhes"""
    id_venda: int
    itens: List[ItemVendaResponse]
    subtotal: float
    desconto: float
    total_venda: float
    valor_comissao: Optional[float]
    status_venda: str
    data_venda: datetime
    data_cancelamento: Optional[datetime] = None
    criado_em: datetime
    atualizado_em: datetime

    class Config:
        from_attributes = True


class VendaListResponse(BaseModel):
    """Schema para retornar venda em lista"""
    id_venda: int
    numero_venda: str
    data_venda: datetime
    cliente_nome: Optional[str] = None
    vendedor_nome: Optional[str] = None
    status_venda: str
    total_venda: float
    valor_comissao: Optional[float]

    class Config:
        from_attributes = True


class VendaComissaoResponse(BaseModel):
    """Schema para retornar comissão"""
    id_venda: int
    numero_venda: str
    vendedor_id: int
    vendedor_nome: Optional[str]
    comissao_percentual: float
    total_venda: float
    valor_comissao: float

    class Config:
        from_attributes = True


class ComissoesVendedorResponse(BaseModel):
    """Schema para retornar comissões do vendedor"""
    id_vendedor: int
    total_vendas: int
    total_faturamento: float
    total_comissao: float
    ticket_medio: float
    vendas: List[VendaComissaoResponse]


class VendasClienteResponse(BaseModel):
    """Schema para retornar vendas do cliente"""
    id_cliente: int
    total_vendas: int
    total_gasto: float
    ticket_medio: float
    ultima_compra: Optional[datetime] = None
    vendas: List[dict]
