"""
Rotas placeholder para o módulo Fiscal.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/fiscal", tags=["Fiscal"])

@router.get("/")
async def fiscal_root():
    return {"module": "Fiscal", "status": "placeholder"}
