"""
Rotas placeholder para o módulo Inventário.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/inventario", tags=["Inventario"])

@router.get("/")
async def inventario_root():
    return {"module": "Inventario", "status": "placeholder"}
