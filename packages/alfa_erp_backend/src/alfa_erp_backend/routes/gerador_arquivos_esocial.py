"""
Rotas placeholder para Gerador de Arquivos - eSocial.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/gerador_arquivos/esocial", tags=["GeradorArquivos", "eSocial"])

@router.get("/")
async def gerador_esocial_root():
    return {"module": "GeradorArquivos - eSocial", "status": "placeholder"}
