"""
Rotas placeholder para o módulo Vendas.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/vendas", tags=["Vendas"])

@router.get("/")
async def vendas_root():
    return {"module": "Vendas", "status": "placeholder"}
