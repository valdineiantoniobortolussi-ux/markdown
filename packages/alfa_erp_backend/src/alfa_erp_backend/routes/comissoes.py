"""
Rotas placeholder para o módulo Comissões.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/comissoes", tags=["Comissoes"])


@router.get("/")
async def comissoes_root():
    """Endpoint placeholder para listar informações de comissões."""
    return {"msg": "Comissões - endpoint placeholder"}
