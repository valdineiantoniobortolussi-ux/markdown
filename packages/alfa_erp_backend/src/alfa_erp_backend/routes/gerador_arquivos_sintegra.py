"""
Rotas placeholder para Gerador de Arquivos - Sintegra.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/gerador_arquivos/sintegra", tags=["GeradorArquivos", "Sintegra"])

@router.get("/")
async def gerador_sintegra_root():
    return {"module": "GeradorArquivos - Sintegra", "status": "placeholder"}
