"""
Rotas placeholder para o módulo CRM.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/crm", tags=["CRM"])

@router.get("/")
async def crm_root():
    return {"module": "CRM", "status": "placeholder"}
