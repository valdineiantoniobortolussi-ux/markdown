"""
Rotas placeholder para o módulo Gôndolas.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/gondolas", tags=["Gondolas"])

@router.get("/")
async def gondolas_root():
    return {"module": "Gondolas", "status": "placeholder"}
