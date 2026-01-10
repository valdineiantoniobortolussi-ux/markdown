"""
Rotas de API para gerenciar Vendas (Flask)

Endpoints:
- POST   /api/v1/vendas                    - Criar venda
- GET    /api/v1/vendas                    - Listar vendas com filtros
- GET    /api/v1/vendas/<id>               - Obter venda
- PUT    /api/v1/vendas/<id>               - Atualizar venda
- DELETE /api/v1/vendas/<id>               - Cancelar venda
- GET    /api/v1/vendas/<id>/comissao      - Obter comissão
- GET    /api/v1/vendas/cliente/<id>       - Vendas por cliente
- GET    /api/v1/vendas/vendedor/<id>      - Vendas por vendedor
"""
from flask import Blueprint, request, jsonify
from pydantic import ValidationError

from alfa_erp_flask.services.vendas_service import VendaService
from alfa_erp_flask.exceptions import (
    VendaNaoEncontradaError,
    EstoqueInsuficienteError,
    ClienteNaoEncontradoError,
    VendedorNaoEncontradoError,
)
from alfa_erp_flask.schemas.vendas import VendaCreate, VendaUpdate

vendas_bp = Blueprint("vendas", __name__, url_prefix="/api/v1/vendas")


@vendas_bp.route("", methods=["POST"])
def criar_venda():
    """Criar nova venda"""
    try:
        data = request.get_json()
        venda_data = VendaCreate(**data)
        venda = VendaService.criar_venda(venda_data)
        
        return jsonify({
            "id_venda": venda.id_venda,
            "numero_venda": venda.numero_venda,
            "status": "Venda criada com sucesso",
            "total": float(venda.total_venda),
            "comissao": float(venda.valor_comissao or 0),
        }), 201
        
    except EstoqueInsuficienteError as e:
        return jsonify({"erro": str(e)}), 400
    except (ClienteNaoEncontradoError, VendedorNaoEncontradoError) as e:
        return jsonify({"erro": str(e)}), 404
    except ValidationError as e:
        return jsonify({"erro": "Dados inválidos", "detalhes": e.errors()}), 422
    except ValueError as e:
        return jsonify({"erro": str(e)}), 400
    except Exception as e:
        return jsonify({"erro": f"Erro ao criar venda: {str(e)}"}), 500


@vendas_bp.route("", methods=["GET"])
def listar_vendas():
    """Listar vendas com paginação e filtros"""
    try:
        skip = request.args.get("skip", 0, type=int)
        limit = request.args.get("limit", 10, type=int)
        status = request.args.get("status")
        id_cliente = request.args.get("id_cliente", type=int)
        id_vendedor = request.args.get("id_vendedor", type=int)
        
        vendas = VendaService.listar_vendas(
            skip=skip,
            limit=limit,
            status=status,
            id_cliente=id_cliente,
            id_vendedor=id_vendedor,
        )
        
        return jsonify({
            "total": len(vendas),
            "vendas": [
                {
                    "id_venda": v.id_venda,
                    "numero_venda": v.numero_venda,
                    "data": v.data_venda.isoformat(),
                    "cliente": v.cliente.nome if v.cliente else None,
                    "vendedor": v.vendedor.nome if v.vendedor else None,
                    "status": v.status_venda,
                    "total": float(v.total_venda),
                }
                for v in vendas
            ],
        }), 200
        
    except Exception as e:
        return jsonify({"erro": f"Erro ao listar vendas: {str(e)}"}), 500


@vendas_bp.route("/<int:venda_id>", methods=["GET"])
def obter_venda(venda_id):
    """Obter detalhes de uma venda"""
    try:
        venda = VendaService.obter_venda(venda_id)
        
        return jsonify({
            "id_venda": venda.id_venda,
            "numero_venda": venda.numero_venda,
            "data_venda": venda.data_venda.isoformat(),
            "cliente": {
                "id": venda.cliente.id_cliente,
                "nome": venda.cliente.nome,
                "cpf_cnpj": venda.cliente.cpf_cnpj,
            },
            "vendedor": {
                "id": venda.vendedor.id_vendedor,
                "nome": venda.vendedor.nome,
            },
            "itens": [
                {
                    "id_item": item.id_item_venda,
                    "produto": item.produto.nome,
                    "quantidade": item.quantidade,
                    "preco_unitario": float(item.preco_unitario),
                    "desconto": float(item.desconto_item),
                    "subtotal": float(item.quantidade * item.preco_unitario - item.desconto_item),
                }
                for item in venda.itens
            ],
            "subtotal": float(venda.subtotal),
            "desconto": float(venda.desconto or 0),
            "total": float(venda.total_venda),
            "comissao": float(venda.valor_comissao or 0),
            "status": venda.status_venda,
            "data_entrega": venda.data_entrega.isoformat() if venda.data_entrega else None,
            "observacoes": venda.observacoes,
        }), 200
        
    except VendaNaoEncontradaError as e:
        return jsonify({"erro": str(e)}), 404
    except Exception as e:
        return jsonify({"erro": f"Erro ao obter venda: {str(e)}"}), 500


@vendas_bp.route("/<int:venda_id>", methods=["PUT"])
def atualizar_venda(venda_id):
    """Atualizar dados da venda"""
    try:
        data = request.get_json()
        venda_data = VendaUpdate(**data)
        venda = VendaService.atualizar_venda(venda_id, venda_data)
        
        return jsonify({
            "id_venda": venda.id_venda,
            "numero_venda": venda.numero_venda,
            "status": "Venda atualizada com sucesso",
        }), 200
        
    except VendaNaoEncontradaError as e:
        return jsonify({"erro": str(e)}), 404
    except ValidationError as e:
        return jsonify({"erro": "Dados inválidos", "detalhes": e.errors()}), 422
    except Exception as e:
        return jsonify({"erro": f"Erro ao atualizar venda: {str(e)}"}), 500


@vendas_bp.route("/<int:venda_id>", methods=["DELETE"])
def cancelar_venda(venda_id):
    """Cancelar venda e reverter estoque"""
    try:
        resultado = VendaService.cancelar_venda(venda_id)
        
        return jsonify({
            "id_venda": venda_id,
            "status": resultado.get("msg"),
        }), 200
        
    except VendaNaoEncontradaError as e:
        return jsonify({"erro": str(e)}), 404
    except ValueError as e:
        return jsonify({"erro": str(e)}), 400
    except Exception as e:
        return jsonify({"erro": f"Erro ao cancelar venda: {str(e)}"}), 500


@vendas_bp.route("/<int:venda_id>/comissao", methods=["GET"])
def obter_comissao(venda_id):
    """Obter detalhes de comissão da venda"""
    try:
        venda = VendaService.obter_venda(venda_id)
        
        vendedor = venda.vendedor
        comissao_percentual = float(vendedor.comissao_percentual) if vendedor else 0
        comissao_valor = float(venda.valor_comissao or 0)
        
        return jsonify({
            "id_venda": venda.id_venda,
            "numero_venda": venda.numero_venda,
            "vendedor": {
                "id": vendedor.id_vendedor,
                "nome": vendedor.nome,
                "comissao_percentual": comissao_percentual,
            },
            "total_venda": float(venda.total_venda),
            "comissao_percentual": comissao_percentual,
            "valor_comissao": comissao_valor,
        }), 200
        
    except VendaNaoEncontradaError as e:
        return jsonify({"erro": str(e)}), 404
    except Exception as e:
        return jsonify({"erro": f"Erro ao obter comissão: {str(e)}"}), 500


@vendas_bp.route("/cliente/<int:id_cliente>", methods=["GET"])
def listar_vendas_cliente(id_cliente):
    """Listar vendas de um cliente"""
    try:
        resultado = VendaService.obter_vendas_cliente(id_cliente)
        
        return jsonify(resultado), 200
        
    except Exception as e:
        return jsonify({"erro": f"Erro ao listar vendas do cliente: {str(e)}"}), 500


@vendas_bp.route("/vendedor/<int:id_vendedor>", methods=["GET"])
def listar_comissoes_vendedor(id_vendedor):
    """Listar comissões de um vendedor"""
    try:
        data_inicio = request.args.get("data_inicio")
        data_fim = request.args.get("data_fim")
        
        resultado = VendaService.obter_comissoes_vendedor(
            id_vendedor=id_vendedor,
            data_inicio=data_inicio,
            data_fim=data_fim,
        )
        
        return jsonify(resultado), 200
        
    except Exception as e:
        return jsonify({"erro": f"Erro ao listar comissões: {str(e)}"}), 500
