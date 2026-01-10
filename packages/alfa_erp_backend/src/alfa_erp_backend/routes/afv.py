"""
Rotas placeholder para o módulo AFV.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/afv", tags=["AFV"])

@router.get("/")
async def afv_root():
    return {"module": "AFV", "status": "placeholder"}
