"""
Rotas para Clientes - Endpoints REST.
"""

from typing import List

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from ..database import get_db
from ..schemas.clientes import ClienteCreate, ClienteResponse, ClienteUpdate
from ..services.clientes_service import ClienteService
from ..utils.exceptions import ClienteJaExisteError, ClienteNaoEncontradoError

router = APIRouter(
    prefix="/api/v1/clientes",
    tags=["Clientes"]
)


@router.post("", response_model=ClienteResponse, status_code=201)
async def criar_cliente(
    cliente_data: ClienteCreate,
    db: Session = Depends(get_db)
):
    """
    Criar novo cliente.

    Exemplo:
    ```json
    {
        "codigo": "CLI001",
        "nome": "Empresa XYZ",
        "email": "contato@xyz.com",
        "tipo": "PJ",
        "cpf_cnpj": "12345678000100",
        "endereco": "Rua A",
        "numero": "123",
        "bairro": "Centro",
        "cidade": "São Paulo",
        "estado": "SP",
        "cep": "01000000",
        "limite_credito": 10000.0
    }
    ```
    """
    try:
        return ClienteService.criar_cliente(db, cliente_data)
    except ClienteJaExisteError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/{cliente_id}", response_model=ClienteResponse)
async def obter_cliente(
    cliente_id: int,
    db: Session = Depends(get_db)
):
    """Obter cliente por ID."""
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
    """
    Listar clientes com paginação.

    Parâmetros:
    - skip: Número de registros a pular (padrão: 0)
    - limit: Número de registros a retornar (padrão: 10, máx: 100)
    - ativo: Filtrar apenas clientes ativos (padrão: true)
    """
    return ClienteService.listar_clientes(db, skip, limit, ativo)


@router.put("/{cliente_id}", response_model=ClienteResponse)
async def atualizar_cliente(
    cliente_id: int,
    cliente_data: ClienteUpdate,
    db: Session = Depends(get_db)
):
    """Atualizar dados do cliente."""
    try:
        return ClienteService.atualizar_cliente(db, cliente_id, cliente_data)
    except ClienteNaoEncontradoError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.delete("/{cliente_id}")
async def deletar_cliente(
    cliente_id: int,
    db: Session = Depends(get_db)
):
    """Deletar cliente (soft delete)."""
    try:
        return ClienteService.deletar_cliente(db, cliente_id)
    except ClienteNaoEncontradoError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get("/{cliente_id}/credito")
async def consultar_credito(
    cliente_id: int,
    db: Session = Depends(get_db)
):
    """Consultar crédito disponível do cliente."""
    try:
        return ClienteService.consultar_credito(db, cliente_id)
    except ClienteNaoEncontradoError as e:
        raise HTTPException(status_code=404, detail=str(e))
