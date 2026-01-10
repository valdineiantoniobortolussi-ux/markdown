"""
Rotas placeholder para o módulo Folha.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/folha", tags=["Folha"])

@router.get("/")
async def folha_root():
    return {"module": "Folha", "status": "placeholder"}
