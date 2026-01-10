"""
Rotas de API para gerenciar Vendas (FastAPI)

Endpoints:
- POST   /api/v1/vendas                    - Criar venda
- GET    /api/v1/vendas                    - Listar vendas com filtros
- GET    /api/v1/vendas/{id}               - Obter venda
- PUT    /api/v1/vendas/{id}               - Atualizar venda
- DELETE /api/v1/vendas/{id}               - Cancelar venda
- GET    /api/v1/vendas/{id}/comissao      - Obter comissão
- GET    /api/v1/vendas/cliente/{id}       - Vendas por cliente
- GET    /api/v1/vendas/vendedor/{id}      - Vendas por vendedor
"""
from fastapi import APIRouter, HTTPException, Query
from pydantic import ValidationError

from alfa_erp_fastapi_opt.services.vendas_service import VendaService
from alfa_erp_fastapi_opt.exceptions import (
    VendaNaoEncontradaError,
    EstoqueInsuficienteError,
    ClienteNaoEncontradoError,
    VendedorNaoEncontradoError,
)
from alfa_erp_fastapi_opt.schemas.vendas import VendaCreate, VendaUpdate

router = APIRouter(prefix="/api/v1/vendas", tags=["vendas"])


@router.post("", status_code=201)
def criar_venda(venda_data: VendaCreate):
    """Criar nova venda"""
    try:
        venda = VendaService.criar_venda(venda_data)
        
        return {
            "id_venda": venda.id_venda,
            "numero_venda": venda.numero_venda,
            "status": "Venda criada com sucesso",
            "total": float(venda.total_venda),
            "comissao": float(venda.valor_comissao or 0),
        }
        
    except EstoqueInsuficienteError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except (ClienteNaoEncontradoError, VendedorNaoEncontradoError) as e:
        raise HTTPException(status_code=404, detail=str(e))
    except ValidationError as e:
        raise HTTPException(status_code=422, detail={"erro": "Dados inválidos", "detalhes": e.errors()})
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao criar venda: {str(e)}")


@router.get("", status_code=200)
def listar_vendas(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    status: str = Query(None),
    id_cliente: int = Query(None, gt=0),
    id_vendedor: int = Query(None, gt=0),
):
    """Listar vendas com paginação e filtros"""
    try:
        vendas = VendaService.listar_vendas(
            skip=skip,
            limit=limit,
            status=status,
            id_cliente=id_cliente,
            id_vendedor=id_vendedor,
        )
        
        return {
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
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao listar vendas: {str(e)}")


@router.get("/{venda_id}", status_code=200)
def obter_venda(venda_id: int):
    """Obter detalhes de uma venda"""
    try:
        venda = VendaService.obter_venda(venda_id)
        
        return {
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
        }
        
    except VendaNaoEncontradaError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao obter venda: {str(e)}")


@router.put("/{venda_id}", status_code=200)
def atualizar_venda(venda_id: int, venda_data: VendaUpdate):
    """Atualizar dados da venda"""
    try:
        venda = VendaService.atualizar_venda(venda_id, venda_data)
        
        return {
            "id_venda": venda.id_venda,
            "numero_venda": venda.numero_venda,
            "status": "Venda atualizada com sucesso",
        }
        
    except VendaNaoEncontradaError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except ValidationError as e:
        raise HTTPException(status_code=422, detail={"erro": "Dados inválidos", "detalhes": e.errors()})
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao atualizar venda: {str(e)}")


@router.delete("/{venda_id}", status_code=200)
def cancelar_venda(venda_id: int):
    """Cancelar venda e reverter estoque"""
    try:
        resultado = VendaService.cancelar_venda(venda_id)
        
        return {
            "id_venda": venda_id,
            "status": resultado.get("msg"),
        }
        
    except VendaNaoEncontradaError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao cancelar venda: {str(e)}")


@router.get("/{venda_id}/comissao", status_code=200)
def obter_comissao(venda_id: int):
    """Obter detalhes de comissão da venda"""
    try:
        venda = VendaService.obter_venda(venda_id)
        
        vendedor = venda.vendedor
        comissao_percentual = float(vendedor.comissao_percentual) if vendedor else 0
        comissao_valor = float(venda.valor_comissao or 0)
        
        return {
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
        }
        
    except VendaNaoEncontradaError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao obter comissão: {str(e)}")


@router.get("/cliente/{id_cliente}", status_code=200)
def listar_vendas_cliente(id_cliente: int):
    """Listar vendas de um cliente"""
    try:
        resultado = VendaService.obter_vendas_cliente(id_cliente)
        
        return resultado
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao listar vendas do cliente: {str(e)}")


@router.get("/vendedor/{id_vendedor}", status_code=200)
def listar_comissoes_vendedor(
    id_vendedor: int,
    data_inicio: str = Query(None),
    data_fim: str = Query(None),
):
    """Listar comissões de um vendedor"""
    try:
        resultado = VendaService.obter_comissoes_vendedor(
            id_vendedor=id_vendedor,
            data_inicio=data_inicio,
            data_fim=data_fim,
        )
        
        return resultado
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao listar comissões: {str(e)}")
