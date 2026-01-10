"""
Rotas placeholder para o módulo Etiquetas.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/etiquetas", tags=["Etiquetas"])

@router.get("/")
async def etiquetas_root():
    return {"module": "Etiquetas", "status": "placeholder"}
