"""
Rotas placeholder para o módulo Frotas.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/frotas", tags=["Frotas"])

@router.get("/")
async def frotas_root():
    return {"module": "Frotas", "status": "placeholder"}
