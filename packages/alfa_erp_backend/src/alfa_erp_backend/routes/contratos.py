"""
Rotas placeholder para o módulo Contratos.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/contratos", tags=["Contratos"])

@router.get("/")
async def contratos_root():
    return {"module": "Contratos", "status": "placeholder"}
