"""
Rotas placeholder para o módulo Contabilidade.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/contabilidade", tags=["Contabilidade"])

@router.get("/")
async def contabilidade_root():
    return {"module": "Contabilidade", "status": "placeholder"}
