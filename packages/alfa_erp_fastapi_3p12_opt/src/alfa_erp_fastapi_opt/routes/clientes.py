"""
Rotas para Clientes (FastAPI)
"""
from typing import List

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from alfa_erp_fastapi_opt.database import get_db
from alfa_erp_fastapi_opt.exceptions import ClienteJaExisteError, ClienteNaoEncontradoError
from alfa_erp_fastapi_opt.schemas.clientes import ClienteCreate, ClienteResponse, ClienteUpdate
from alfa_erp_fastapi_opt.services.clientes_service import ClienteService

router = APIRouter(
    prefix="/clientes",
    tags=["Clientes"]
)


@router.post("", response_model=ClienteResponse, status_code=201)
async def criar_cliente(
    cliente_data: ClienteCreate,
    db: Session = Depends(get_db)
):
    """Criar novo cliente"""
    try:
        return ClienteService.criar_cliente(db, cliente_data)
    except ClienteJaExisteError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/{cliente_id}", response_model=ClienteResponse)
async def obter_cliente(
    cliente_id: int,
    db: Session = Depends(get_db)
):
    """Obter cliente por ID"""
    try:
        return ClienteService.obter_cliente(db, cliente_id)
    except ClienteNaoEncontradoError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get("", response_model=List[ClienteResponse])
async def listar_clientes(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    ativo: bool = Query(True),
    db: Session = Depends(get_db)
):
    """Listar clientes com paginação"""
    return ClienteService.listar_clientes(db, skip, limit, ativo)


@router.put("/{cliente_id}", response_model=ClienteResponse)
async def atualizar_cliente(
    cliente_id: int,
    cliente_data: ClienteUpdate,
    db: Session = Depends(get_db)
):
    """Atualizar cliente"""
    try:
        return ClienteService.atualizar_cliente(db, cliente_id, cliente_data)
    except ClienteNaoEncontradoError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.delete("/{cliente_id}")
async def deletar_cliente(
    cliente_id: int,
    db: Session = Depends(get_db)
):
    """Deletar cliente (soft delete)"""
    try:
        return ClienteService.deletar_cliente(db, cliente_id)
    except ClienteNaoEncontradoError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get("/{cliente_id}/credito")
async def consultar_credito(
    cliente_id: int,
    db: Session = Depends(get_db)
):
    """Consultar crédito do cliente"""
    try:
        return ClienteService.consultar_credito(db, cliente_id)
    except ClienteNaoEncontradoError as e:
        raise HTTPException(status_code=404, detail=str(e))
