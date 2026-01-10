"""
Rotas/Blueprints para Clientes (Flask)
"""
from flask import Blueprint, jsonify, request

from alfa_erp_flask.exceptions import ClienteJaExisteError, ClienteNaoEncontradoError
from alfa_erp_flask.schemas.clientes import ClienteCreate, ClienteResponse, ClienteUpdate
from alfa_erp_flask.services.clientes_service import ClienteService

clientes_bp = Blueprint("clientes", __name__, url_prefix="/api/v1/clientes")


@clientes_bp.route("", methods=["POST"])
def criar_cliente():
    """Criar novo cliente"""
    try:
        data = request.get_json()
        cliente_data = ClienteCreate(**data)
        cliente = ClienteService.criar_cliente(cliente_data)
        return jsonify(ClienteResponse.model_validate(cliente).model_dump()), 201
    except ClienteJaExisteError as e:
        return jsonify({"detail": str(e)}), 400
    except Exception as e:
        return jsonify({"detail": f"Erro ao criar cliente: {str(e)}"}), 422


@clientes_bp.route("/<int:cliente_id>", methods=["GET"])
def obter_cliente(cliente_id):
    """Obter cliente por ID"""
    try:
        cliente = ClienteService.obter_cliente(cliente_id)
        return jsonify(ClienteResponse.model_validate(cliente).model_dump()), 200
    except ClienteNaoEncontradoError as e:
        return jsonify({"detail": str(e)}), 404


@clientes_bp.route("", methods=["GET"])
def listar_clientes():
    """Listar clientes com paginação"""
    skip = request.args.get("skip", 0, type=int)
    limit = request.args.get("limit", 10, type=int)
    ativo = request.args.get("ativo", "true", type=str).lower() == "true"

    clientes = ClienteService.listar_clientes(skip, limit, ativo)
    return (
        jsonify([ClienteResponse.model_validate(c).model_dump() for c in clientes]),
        200,
    )


@clientes_bp.route("/<int:cliente_id>", methods=["PUT"])
def atualizar_cliente(cliente_id):
    """Atualizar cliente"""
    try:
        data = request.get_json()
        cliente_data = ClienteUpdate(**data)
        cliente = ClienteService.atualizar_cliente(cliente_id, cliente_data)
        return jsonify(ClienteResponse.model_validate(cliente).model_dump()), 200
    except ClienteNaoEncontradoError as e:
        return jsonify({"detail": str(e)}), 404
    except Exception as e:
        return jsonify({"detail": f"Erro ao atualizar cliente: {str(e)}"}), 422


@clientes_bp.route("/<int:cliente_id>", methods=["DELETE"])
def deletar_cliente(cliente_id):
    """Deletar cliente (soft delete)"""
    try:
        resultado = ClienteService.deletar_cliente(cliente_id)
        return jsonify(resultado), 200
    except ClienteNaoEncontradoError as e:
        return jsonify({"detail": str(e)}), 404


@clientes_bp.route("/<int:cliente_id>/credito", methods=["GET"])
def consultar_credito(cliente_id):
    """Consultar crédito disponível do cliente"""
    try:
        credito = ClienteService.consultar_credito(cliente_id)
        return jsonify(credito), 200
    except ClienteNaoEncontradoError as e:
        return jsonify({"detail": str(e)}), 404
