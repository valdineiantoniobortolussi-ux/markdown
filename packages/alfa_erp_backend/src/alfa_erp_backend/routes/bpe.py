"""
Rotas placeholder para o módulo BP-e.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/bpe", tags=["BP-e"])

@router.get("/")
async def bpe_root():
    return {"module": "BP-e", "status": "placeholder"}
