"""
Rotas placeholder para o módulo SPED (genérico).
"""

from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/sped", tags=["SPED"])

@router.get("/")
async def sped_root():
    return {"module": "SPED", "status": "placeholder"}
