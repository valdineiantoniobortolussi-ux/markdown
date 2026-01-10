"""
Service de negócio para Clientes (Flask)
"""
from sqlalchemy.exc import IntegrityError

from alfa_erp_flask.database import db
from alfa_erp_flask.exceptions import ClienteJaExisteError, ClienteNaoEncontradoError
from alfa_erp_flask.models.clientes import Cliente
from alfa_erp_flask.schemas.clientes import ClienteCreate, ClienteUpdate


class ClienteService:
    """Serviço de negócio para operações de Cliente"""

    @staticmethod
    def criar_cliente(cliente_data: ClienteCreate) -> Cliente:
        """Criar novo cliente"""
        try:
            novo_cliente = Cliente(**cliente_data.model_dump())
            db.session.add(novo_cliente)
            db.session.commit()
            return novo_cliente
        except IntegrityError as e:
            db.session.rollback()
            raise ClienteJaExisteError(
                f"Cliente com código '{cliente_data.codigo}' ou CPF/CNPJ já existe"
            ) from e

    @staticmethod
    def obter_cliente(cliente_id: int) -> Cliente:
        """Obter cliente por ID"""
        cliente = Cliente.query.get(cliente_id)
        if not cliente:
            raise ClienteNaoEncontradoError(f"Cliente com ID {cliente_id} não encontrado")
        return cliente

    @staticmethod
    def listar_clientes(skip: int = 0, limit: int = 10, ativo: bool = True) -> list[Cliente]:
        """Listar clientes com paginação"""
        query = Cliente.query
        if ativo is not None:
            query = query.filter(Cliente.ativo == ativo)
        return query.offset(skip).limit(limit).all()

    @staticmethod
    def atualizar_cliente(cliente_id: int, cliente_data: ClienteUpdate) -> Cliente:
        """Atualizar cliente"""
        cliente = ClienteService.obter_cliente(cliente_id)
        update_data = cliente_data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(cliente, key, value)
        db.session.commit()
        return cliente

    @staticmethod
    def deletar_cliente(cliente_id: int) -> dict:
        """Deletar cliente (soft delete)"""
        cliente = ClienteService.obter_cliente(cliente_id)
        cliente.ativo = False
        db.session.commit()
        return {"msg": f"Cliente {cliente_id} deletado com sucesso"}

    @staticmethod
    def consultar_credito(cliente_id: int) -> dict:
        """Consultar crédito disponível do cliente"""
        cliente = ClienteService.obter_cliente(cliente_id)
        return {
            "cliente_id": cliente.id,
            "limite": cliente.limite_credito,
            "disponivel": cliente.credito_disponivel or cliente.limite_credito,
        }
