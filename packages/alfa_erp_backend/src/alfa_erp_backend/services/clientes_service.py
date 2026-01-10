"""
Serviço de Clientes - Lógica de negócio.
"""

from typing import List, Optional

from sqlalchemy.orm import Session

from ..models.clientes import Cliente
from ..schemas.clientes import ClienteCreate, ClienteUpdate
from ..utils.exceptions import ClienteJaExisteError, ClienteNaoEncontradoError


class ClienteService:
    """Serviço para gerenciar Clientes."""

    @staticmethod
    def criar_cliente(db: Session, cliente_data: ClienteCreate) -> Cliente:
        """Criar novo cliente."""
        # Verificar se cliente já existe
        cliente_existente = db.query(Cliente).filter(
            Cliente.codigo == cliente_data.codigo
        ).first()

        if cliente_existente:
            raise ClienteJaExisteError(f"Cliente {cliente_data.codigo} já existe")

        # Criar cliente
        novo_cliente = Cliente(**cliente_data.dict())
        novo_cliente.credito_disponivel = novo_cliente.limite_credito

        db.add(novo_cliente)
        db.commit()
        db.refresh(novo_cliente)

        return novo_cliente

    @staticmethod
    def obter_cliente(db: Session, cliente_id: int) -> Cliente:
        """Obter cliente por ID."""
        cliente = db.query(Cliente).filter(Cliente.id == cliente_id).first()
        if not cliente:
            raise ClienteNaoEncontradoError(f"Cliente {cliente_id} não encontrado")
        return cliente

    @staticmethod
    def listar_clientes(
        db: Session,
        skip: int = 0,
        limit: int = 10,
        ativo: Optional[bool] = None
    ) -> List[Cliente]:
        """Listar clientes com paginação."""
        query = db.query(Cliente)

        if ativo is not None:
            query = query.filter(Cliente.ativo == ativo)

        return query.offset(skip).limit(limit).all()

    @staticmethod
    def atualizar_cliente(
        db: Session,
        cliente_id: int,
        cliente_data: ClienteUpdate
    ) -> Cliente:
        """Atualizar cliente."""
        cliente = ClienteService.obter_cliente(db, cliente_id)

        update_data = cliente_data.dict(exclude_unset=True)
        for campo, valor in update_data.items():
            setattr(cliente, campo, valor)

        db.add(cliente)
        db.commit()
        db.refresh(cliente)

        return cliente

    @staticmethod
    def deletar_cliente(db: Session, cliente_id: int) -> dict:
        """Deletar cliente (soft delete)."""
        cliente = ClienteService.obter_cliente(db, cliente_id)
        cliente.ativo = False

        db.add(cliente)
        db.commit()

        return {"mensagem": f"Cliente {cliente_id} deletado"}

    @staticmethod
    def consultar_credito(db: Session, cliente_id: int) -> dict:
        """Consultar crédito disponível do cliente."""
        cliente = ClienteService.obter_cliente(db, cliente_id)

        return {
            "cliente_id": cliente.id,
            "nome": cliente.nome,
            "limite_credito": cliente.limite_credito,
            "credito_disponivel": cliente.credito_disponivel,
            "utilizado": cliente.limite_credito - cliente.credito_disponivel
        }
