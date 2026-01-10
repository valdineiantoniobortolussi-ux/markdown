"""
Rotas placeholder para o módulo NFe.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/nfe", tags=["NFe"])

@router.get("/")
async def nfe_root():
    return {"module": "NFe", "status": "placeholder"}
