"""
Rotas placeholder para o módulo Compras.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/compras", tags=["Compras"])

@router.get("/")
async def compras_root():
    return {"module": "Compras", "status": "placeholder"}
