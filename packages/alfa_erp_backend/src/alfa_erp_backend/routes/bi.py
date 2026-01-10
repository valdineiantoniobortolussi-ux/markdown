"""
Rotas placeholder para o módulo BI.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/bi", tags=["BI"])

@router.get("/")
async def bi_root():
    return {"module": "BI", "status": "placeholder"}
