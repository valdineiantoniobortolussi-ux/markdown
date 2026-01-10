"""
Rotas placeholder para o módulo Ponto.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/ponto", tags=["Ponto"])

@router.get("/")
async def ponto_root():
    return {"module": "Ponto", "status": "placeholder"}
