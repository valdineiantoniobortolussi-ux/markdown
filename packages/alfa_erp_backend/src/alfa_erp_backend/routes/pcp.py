"""
Rotas placeholder para o módulo PCP (Planejamento e Controle da Produção).
"""

from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/pcp", tags=["PCP"])

@router.get("/")
async def pcp_root():
    return {"module": "PCP", "status": "placeholder"}
