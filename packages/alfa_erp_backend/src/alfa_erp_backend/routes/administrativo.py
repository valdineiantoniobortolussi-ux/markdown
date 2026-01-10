"""
Rotas placeholder para o módulo Administrativo.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/administrativo", tags=["Administrativo"])

@router.get("/")
async def administrativo_root():
    return {"module": "Administrativo", "status": "placeholder"}
