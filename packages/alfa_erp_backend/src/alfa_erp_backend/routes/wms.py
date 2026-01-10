"""
Rotas placeholder para o módulo WMS.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/wms", tags=["WMS"])

@router.get("/")
async def wms_root():
    return {"module": "WMS", "status": "placeholder"}
