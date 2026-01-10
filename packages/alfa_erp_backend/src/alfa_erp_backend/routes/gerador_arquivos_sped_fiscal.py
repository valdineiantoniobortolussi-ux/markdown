"""
Rotas placeholder para Gerador de Arquivos - SPED Fiscal.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/gerador_arquivos/sped_fiscal", tags=["GeradorArquivos", "SPED Fiscal"])

@router.get("/")
async def gerador_sped_fiscal_root():
    return {"module": "GeradorArquivos - SPED Fiscal", "status": "placeholder"}
