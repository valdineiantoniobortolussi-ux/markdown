"""
Rotas placeholder para o módulo Estoque.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/estoque", tags=["Estoque"])

@router.get("/")
async def estoque_root():
    return {"module": "Estoque", "status": "placeholder"}
