"""
Rotas placeholder para o módulo Loja Virtual.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/loja_virtual", tags=["LojaVirtual"])

@router.get("/")
async def loja_virtual_root():
    return {"module": "Loja Virtual", "status": "placeholder"}
