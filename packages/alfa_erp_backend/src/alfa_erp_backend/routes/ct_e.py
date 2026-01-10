"""
Rotas placeholder para o módulo CT-e.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/ct-e", tags=["CT-e"])

@router.get("/")
async def ct_e_root():
    return {"module": "CT-e", "status": "placeholder"}
