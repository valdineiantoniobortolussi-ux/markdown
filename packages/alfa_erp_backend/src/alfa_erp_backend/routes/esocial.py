"""
Rotas placeholder para o módulo eSocial.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/esocial", tags=["eSocial"])

@router.get("/")
async def esocial_root():
    return {"module": "eSocial", "status": "placeholder"}
