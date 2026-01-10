"""
Rotas placeholder para o módulo Patrimônio.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/patrimonio", tags=["Patrimonio"])

@router.get("/")
async def patrimonio_root():
    return {"module": "Patrimonio", "status": "placeholder"}
