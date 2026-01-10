"""
Rotas placeholder para Gerador de Arquivos - REINF.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/gerador_arquivos/reinf", tags=["GeradorArquivos", "REINF"])

@router.get("/")
async def gerador_reinf_root():
    return {"module": "GeradorArquivos - REINF", "status": "placeholder"}
