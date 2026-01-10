"""
Rotas placeholder para Gerador de Arquivos - SPED Contribuições.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/gerador_arquivos/sped_contribuicoes", tags=["GeradorArquivos", "SPED Contribuicoes"])

@router.get("/")
async def gerador_sped_contribuicoes_root():
    return {"module": "GeradorArquivos - SPED Contribuicoes", "status": "placeholder"}
