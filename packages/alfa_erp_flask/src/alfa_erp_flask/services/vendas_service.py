"""
Service de negócio para Vendas (Flask)

Responsável por:
- Criar vendas com cálculo automático de totais
- Validar estoque disponível
- Calcular comissão de vendedor
- Atualizar crédito do cliente
- Registrar movimentações de estoque
"""
from datetime import datetime, date
from decimal import Decimal
from sqlalchemy.exc import IntegrityError

from alfa_erp_flask.database import db
from alfa_erp_flask.exceptions import (
    VendaNaoEncontradaError,
    EstoqueInsuficienteError,
    ClienteNaoEncontradoError,
    VendedorNaoEncontradoError,
)
from alfa_erp_flask.models.erp_models import (
    Venda,
    ItemVenda,
    Cliente,
    Vendedor,
    Produto,
    Estoque,
    MovimentacaoEstoque,
)
from alfa_erp_flask.schemas.vendas import VendaCreate, VendaUpdate


class VendaService:
    """Serviço de negócio para operações de Venda"""

    @staticmethod
    def validar_estoque(id_produto: int, quantidade: int) -> Estoque:
        """Validar se produto tem estoque suficiente"""
        estoque = db.session.query(Estoque).filter(
            Estoque.id_produto == id_produto
        ).first()
        
        if not estoque:
            raise EstoqueInsuficienteError(
                f"Produto {id_produto} não possui registro de estoque"
            )
        
        if estoque.quantidade_disponivel < quantidade:
            raise EstoqueInsuficienteError(
                f"Estoque insuficiente. Disponível: {estoque.quantidade_disponivel}, "
                f"Solicitado: {quantidade}"
            )
        
        return estoque

    @staticmethod
    def validar_cliente(id_cliente: int) -> Cliente:
        """Validar se cliente existe e está ativo"""
        cliente = db.session.query(Cliente).filter(
            Cliente.id_cliente == id_cliente
        ).first()
        
        if not cliente:
            raise ClienteNaoEncontradoError(f"Cliente {id_cliente} não encontrado")
        
        if not cliente.ativo:
            raise ClienteNaoEncontradoError(f"Cliente {id_cliente} está inativo")
        
        return cliente

    @staticmethod
    def validar_vendedor(id_vendedor: int) -> Vendedor:
        """Validar se vendedor existe e está ativo"""
        vendedor = db.session.query(Vendedor).filter(
            Vendedor.id_vendedor == id_vendedor
        ).first()
        
        if not vendedor:
            raise VendedorNaoEncontradoError(f"Vendedor {id_vendedor} não encontrado")
        
        if not vendedor.ativo:
            raise VendedorNaoEncontradoError(f"Vendedor {id_vendedor} está inativo")
        
        return vendedor

    @staticmethod
    def calcular_comissao(total_venda: float, comissao_percentual: float) -> float:
        """Calcular comissão do vendedor"""
        return float(Decimal(str(total_venda)) * Decimal(str(comissao_percentual)) / Decimal("100"))

    @staticmethod
    def reservar_estoque(id_produto: int, quantidade: int, id_venda: int) -> None:
        """Reservar quantidade de estoque para venda"""
        estoque = db.session.query(Estoque).filter(
            Estoque.id_produto == id_produto
        ).first()
        
        if estoque:
            estoque.quantidade_reservada += quantidade
            db.session.commit()

    @staticmethod
    def liberar_estoque(id_produto: int, quantidade: int) -> None:
        """Liberar estoque reservado (cancelamento de venda)"""
        estoque = db.session.query(Estoque).filter(
            Estoque.id_produto == id_produto
        ).first()
        
        if estoque and estoque.quantidade_reservada > 0:
            estoque.quantidade_reservada = max(0, estoque.quantidade_reservada - quantidade)
            db.session.commit()

    @staticmethod
    def registrar_movimentacao(id_produto: int, tipo: str, quantidade: int, 
                              documento_ref: str, usuario: str = "SISTEMA") -> None:
        """Registrar movimentação de estoque"""
        movimentacao = MovimentacaoEstoque(
            id_produto=id_produto,
            tipo_movimento=tipo,
            quantidade=quantidade,
            documento_referencia=documento_ref,
            usuario_responsavel=usuario,
            motivo=f"Venda {documento_ref}"
        )
        db.session.add(movimentacao)
        db.session.commit()

    @staticmethod
    def atualizar_credito_cliente(id_cliente: int, valor_venda: float) -> None:
        """Atualizar crédito utilizado do cliente"""
        cliente = db.session.query(Cliente).filter(
            Cliente.id_cliente == id_cliente
        ).first()
        
        if cliente:
            cliente.credito_utilizado = float(
                Decimal(str(cliente.credito_utilizado or 0)) + Decimal(str(valor_venda))
            )
            db.session.commit()

    @staticmethod
    def criar_venda(venda_data: VendaCreate) -> Venda:
        """Criar nova venda com itens, estoque e crédito"""
        try:
            # 1. Validações iniciais
            cliente = VendaService.validar_cliente(venda_data.id_cliente)
            vendedor = VendaService.validar_vendedor(venda_data.id_vendedor)
            
            # 2. Validar estoque para todos os itens
            for item in venda_data.itens:
                VendaService.validar_estoque(item.id_produto, item.quantidade)
            
            # 3. Calcular totais
            subtotal = sum(
                float(item.quantidade * item.preco_unitario - (item.desconto_item or 0))
                for item in venda_data.itens
            )
            desconto_total = float(venda_data.desconto or 0)
            total_venda = subtotal - desconto_total
            
            # 4. Calcular comissão
            comissao_percentual = float(vendedor.comissao_percentual)
            valor_comissao = VendaService.calcular_comissao(total_venda, comissao_percentual)
            
            # 5. Criar venda
            nova_venda = Venda(
                numero_venda=venda_data.numero_venda,
                id_cliente=venda_data.id_cliente,
                id_vendedor=venda_data.id_vendedor,
                data_venda=datetime.utcnow(),
                status_venda="CONFIRMADA",
                subtotal=subtotal,
                desconto=desconto_total,
                total_venda=total_venda,
                valor_comissao=valor_comissao,
                observacoes=venda_data.observacoes,
                data_entrega=datetime.strptime(venda_data.data_entrega, "%Y-%m-%d").date() 
                             if venda_data.data_entrega else None,
            )
            
            # 6. Adicionar itens da venda
            for item in venda_data.itens:
                item_venda = ItemVenda(
                    id_produto=item.id_produto,
                    quantidade=item.quantidade,
                    preco_unitario=item.preco_unitario,
                    desconto_item=item.desconto_item or 0,
                    numero_serie=item.numero_serie,
                )
                nova_venda.itens.append(item_venda)
            
            db.session.add(nova_venda)
            db.session.commit()
            
            # 7. Após confirmar venda, atualizar estoque e crédito
            for item in venda_data.itens:
                # Registrar movimentação de estoque
                VendaService.registrar_movimentacao(
                    item.id_produto,
                    "SAIDA",
                    item.quantidade,
                    nova_venda.numero_venda
                )
                
                # Atualizar estoque
                estoque = db.session.query(Estoque).filter(
                    Estoque.id_produto == item.id_produto
                ).first()
                if estoque:
                    estoque.quantidade_atual -= item.quantidade
                    estoque.quantidade_reservada = max(0, estoque.quantidade_reservada - item.quantidade)
            
            # Atualizar crédito do cliente
            VendaService.atualizar_credito_cliente(venda_data.id_cliente, total_venda)
            
            db.session.commit()
            return nova_venda
            
        except (ClienteNaoEncontradoError, VendedorNaoEncontradoError, EstoqueInsuficienteError):
            db.session.rollback()
            raise
        except IntegrityError as e:
            db.session.rollback()
            raise ValueError(f"Erro de integridade: {str(e)}") from e
        except Exception as e:
            db.session.rollback()
            raise ValueError(f"Erro ao criar venda: {str(e)}") from e

    @staticmethod
    def obter_venda(venda_id: int) -> Venda:
        """Obter venda por ID com itens"""
        venda = db.session.query(Venda).filter(
            Venda.id_venda == venda_id
        ).first()
        
        if not venda:
            raise VendaNaoEncontradaError(f"Venda {venda_id} não encontrada")
        
        return venda

    @staticmethod
    def listar_vendas(skip: int = 0, limit: int = 10, 
                     status: str = None, id_cliente: int = None,
                     id_vendedor: int = None) -> list[Venda]:
        """Listar vendas com filtros opcionais e paginação"""
        query = db.session.query(Venda)
        
        if status:
            query = query.filter(Venda.status_venda == status)
        if id_cliente:
            query = query.filter(Venda.id_cliente == id_cliente)
        if id_vendedor:
            query = query.filter(Venda.id_vendedor == id_vendedor)
        
        return query.order_by(Venda.data_venda.desc()).offset(skip).limit(limit).all()

    @staticmethod
    def atualizar_venda(venda_id: int, venda_data: VendaUpdate) -> Venda:
        """Atualizar venda (apenas campos específicos)"""
        venda = VendaService.obter_venda(venda_id)
        
        update_data = venda_data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            if value is not None:
                setattr(venda, key, value)
        
        db.session.commit()
        return venda

    @staticmethod
    def cancelar_venda(venda_id: int) -> dict:
        """Cancelar venda e reverter estoque/crédito"""
        venda = VendaService.obter_venda(venda_id)
        
        if venda.status_venda == "CANCELADA":
            raise ValueError(f"Venda {venda_id} já foi cancelada")
        
        try:
            # Reverter estoque
            for item in venda.itens:
                estoque = db.session.query(Estoque).filter(
                    Estoque.id_produto == item.id_produto
                ).first()
                if estoque:
                    estoque.quantidade_atual += item.quantidade
                
                # Registrar movimentação
                VendaService.registrar_movimentacao(
                    item.id_produto,
                    "DEVOLUCAO",
                    item.quantidade,
                    venda.numero_venda
                )
            
            # Reverter crédito
            cliente = db.session.query(Cliente).filter(
                Cliente.id_cliente == venda.id_cliente
            ).first()
            if cliente:
                cliente.credito_utilizado = max(
                    0,
                    float(Decimal(str(cliente.credito_utilizado or 0)) - 
                          Decimal(str(venda.total_venda)))
                )
            
            venda.status_venda = "CANCELADA"
            venda.data_cancelamento = datetime.utcnow()
            
            db.session.commit()
            return {"msg": f"Venda {venda_id} cancelada com sucesso"}
            
        except Exception as e:
            db.session.rollback()
            raise ValueError(f"Erro ao cancelar venda: {str(e)}") from e

    @staticmethod
    def obter_comissoes_vendedor(id_vendedor: int, 
                                data_inicio: str = None,
                                data_fim: str = None) -> dict:
        """Obter comissões de vendedor por período"""
        query = db.session.query(Venda).filter(
            Venda.id_vendedor == id_vendedor,
            Venda.status_venda != "CANCELADA"
        )
        
        if data_inicio:
            data_ini = datetime.strptime(data_inicio, "%Y-%m-%d")
            query = query.filter(Venda.data_venda >= data_ini)
        
        if data_fim:
            data_end = datetime.strptime(data_fim, "%Y-%m-%d")
            query = query.filter(Venda.data_venda <= data_end)
        
        vendas = query.all()
        
        total_vendas = len(vendas)
        total_faturamento = sum(v.total_venda for v in vendas)
        total_comissao = sum(v.valor_comissao or 0 for v in vendas)
        
        return {
            "id_vendedor": id_vendedor,
            "total_vendas": total_vendas,
            "total_faturamento": float(total_faturamento),
            "total_comissao": float(total_comissao),
            "ticket_medio": float(total_faturamento / total_vendas) if total_vendas > 0 else 0,
            "vendas": [
                {
                    "id_venda": v.id_venda,
                    "numero_venda": v.numero_venda,
                    "data": v.data_venda.isoformat(),
                    "total": float(v.total_venda),
                    "comissao": float(v.valor_comissao or 0),
                }
                for v in vendas
            ],
        }

    @staticmethod
    def obter_vendas_cliente(id_cliente: int) -> dict:
        """Obter histórico de vendas do cliente"""
        vendas = db.session.query(Venda).filter(
            Venda.id_cliente == id_cliente,
            Venda.status_venda != "CANCELADA"
        ).order_by(Venda.data_venda.desc()).all()
        
        total_gasto = sum(v.total_venda for v in vendas)
        
        return {
            "id_cliente": id_cliente,
            "total_vendas": len(vendas),
            "total_gasto": float(total_gasto),
            "ticket_medio": float(total_gasto / len(vendas)) if vendas else 0,
            "ultima_compra": vendas[0].data_venda.isoformat() if vendas else None,
            "vendas": [
                {
                    "id_venda": v.id_venda,
                    "numero_venda": v.numero_venda,
                    "data": v.data_venda.isoformat(),
                    "total": float(v.total_venda),
                }
                for v in vendas
            ],
        }
