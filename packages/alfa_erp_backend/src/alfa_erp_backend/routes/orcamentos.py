"""
Rotas placeholder para o módulo Orçamentos.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/orcamentos", tags=["Orcamentos"])

@router.get("/")
async def orcamentos_root():
    return {"module": "Orcamentos", "status": "placeholder"}
