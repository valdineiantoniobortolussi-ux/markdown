"""
Rotas placeholder para o módulo Agenda.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/agenda", tags=["Agenda"])

@router.get("/")
async def agenda_root():
    return {"module": "Agenda", "status": "placeholder"}
