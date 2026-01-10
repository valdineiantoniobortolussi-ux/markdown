"""
Rotas placeholder para o módulo Projetos.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/projetos", tags=["Projetos"])

@router.get("/")
async def projetos_root():
    return {"module": "Projetos", "status": "placeholder"}
