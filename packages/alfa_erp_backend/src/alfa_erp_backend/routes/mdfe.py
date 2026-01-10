"""
Rotas placeholder para o módulo MDF-e.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/mdfe", tags=["MDF-e"])

@router.get("/")
async def mdfe_root():
    return {"module": "MDF-e", "status": "placeholder"}
