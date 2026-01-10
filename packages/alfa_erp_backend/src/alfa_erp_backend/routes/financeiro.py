"""
Rotas placeholder para o módulo Financeiro.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/financeiro", tags=["Financeiro"])

@router.get("/")
async def financeiro_root():
    return {"module": "Financeiro", "status": "placeholder"}
