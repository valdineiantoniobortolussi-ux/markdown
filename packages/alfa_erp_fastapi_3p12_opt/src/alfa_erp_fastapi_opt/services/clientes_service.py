"""
Service para Clientes (FastAPI)
"""
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from alfa_erp_fastapi_opt.exceptions import ClienteJaExisteError, ClienteNaoEncontradoError
from alfa_erp_fastapi_opt.models.clientes import Cliente
from alfa_erp_fastapi_opt.schemas.clientes import ClienteCreate, ClienteUpdate


class ClienteService:
    """Serviço de negócio para Clientes"""

    @staticmethod
    def criar_cliente(db: Session, cliente_data: ClienteCreate) -> Cliente:
        """Criar novo cliente"""
        try:
            novo_cliente = Cliente(**cliente_data.model_dump())
            db.add(novo_cliente)
            db.commit()
            db.refresh(novo_cliente)
            return novo_cliente
        except IntegrityError as e:
            db.rollback()
            raise ClienteJaExisteError(
                f"Cliente com código '{cliente_data.codigo}' ou CPF/CNPJ já existe"
            ) from e

    @staticmethod
    def obter_cliente(db: Session, cliente_id: int) -> Cliente:
        """Obter cliente por ID"""
        cliente = db.query(Cliente).filter(Cliente.id == cliente_id).first()
        if not cliente:
            raise ClienteNaoEncontradoError(f"Cliente com ID {cliente_id} não encontrado")
        return cliente

    @staticmethod
    def listar_clientes(
        db: Session, skip: int = 0, limit: int = 10, ativo: bool = True
    ) -> list[Cliente]:
        """Listar clientes"""
        query = db.query(Cliente)
        if ativo is not None:
            query = query.filter(Cliente.ativo == ativo)
        return query.offset(skip).limit(limit).all()

    @staticmethod
    def atualizar_cliente(
        db: Session, cliente_id: int, cliente_data: ClienteUpdate
    ) -> Cliente:
        """Atualizar cliente"""
        cliente = ClienteService.obter_cliente(db, cliente_id)
        update_data = cliente_data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(cliente, key, value)
        db.commit()
        db.refresh(cliente)
        return cliente

    @staticmethod
    def deletar_cliente(db: Session, cliente_id: int) -> dict:
        """Deletar cliente (soft delete)"""
        cliente = ClienteService.obter_cliente(db, cliente_id)
        cliente.ativo = False
        db.commit()
        return {"msg": f"Cliente {cliente_id} deletado com sucesso"}

    @staticmethod
    def consultar_credito(db: Session, cliente_id: int) -> dict:
        """Consultar crédito"""
        cliente = ClienteService.obter_cliente(db, cliente_id)
        return {
            "cliente_id": cliente.id,
            "limite": cliente.limite_credito,
            "disponivel": cliente.credito_disponivel or cliente.limite_credito,
        }
