"""
Rotas placeholder para Gerador de Arquivos - SPED Contábil.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/gerador_arquivos/sped_contabil", tags=["GeradorArquivos", "SPED Contabil"])

@router.get("/")
async def gerador_sped_contabil_root():
    return {"module": "GeradorArquivos - SPED Contabil", "status": "placeholder"}
