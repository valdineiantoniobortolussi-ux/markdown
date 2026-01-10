"""
Rotas placeholder para o módulo Cadastros.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/cadastros", tags=["Cadastros"])

@router.get("/")
async def cadastros_root():
    return {"module": "Cadastros", "status": "placeholder"}
