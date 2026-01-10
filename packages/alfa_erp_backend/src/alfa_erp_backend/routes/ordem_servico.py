"""
Rotas placeholder para o módulo OS (Ordem de Serviço).
"""

from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/os", tags=["OrdemServico"])

@router.get("/")
async def ordem_servico_root():
    return {"module": "OrdemServico", "status": "placeholder"}
