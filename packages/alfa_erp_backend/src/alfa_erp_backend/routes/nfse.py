"""
Rotas placeholder para o módulo NFS-e.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/nfse", tags=["NFS-e"])

@router.get("/")
async def nfse_root():
    return {"module": "NFS-e", "status": "placeholder"}
