"""
Rotas placeholder para o módulo GED.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/ged", tags=["GED"])

@router.get("/")
async def ged_root():
    return {"module": "GED", "status": "placeholder"}
