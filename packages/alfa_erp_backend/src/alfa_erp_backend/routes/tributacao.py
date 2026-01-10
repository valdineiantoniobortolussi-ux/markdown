"""
Rotas placeholder para o módulo Tributação.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/tributacao", tags=["Tributacao"])

@router.get("/")
async def tributacao_root():
    return {"module": "Tributacao", "status": "placeholder"}
