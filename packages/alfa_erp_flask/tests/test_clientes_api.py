"""Testes do módulo Clientes (Flask)"""
import json

import pytest
from alfa_erp_flask.app import create_app
from alfa_erp_flask.config import TestingConfig
from alfa_erp_flask.database import db
from alfa_erp_flask.models.clientes import Cliente


@pytest.fixture
def app():
    """Criar app Flask para testes"""
    app = create_app(TestingConfig)
    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()


@pytest.fixture
def client(app):
    """Cliente de teste Flask"""
    return app.test_client()


@pytest.fixture
def cliente_valido():
    """Dados válidos de cliente para testes"""
    return {
        "codigo": "CLI001",
        "nome": "Empresa XYZ Ltda",
        "email": "contato@xyzltda.com",
        "tipo": "PJ",
        "cpf_cnpj": "12345678000100",
        "endereco": "Rua A, 123",
        "numero": "123",
        "bairro": "Centro",
        "cidade": "São Paulo",
        "estado": "SP",
        "cep": "01000000",
        "limite_credito": 10000.0,
        "dias_pagamento": 30,
    }


class TestClientesAPI:
    """Testes da API de Clientes"""

    def test_criar_cliente(self, client, cliente_valido):
        """Teste criar novo cliente"""
        response = client.post("/api/v1/clientes", json=cliente_valido)
        assert response.status_code == 201
        data = json.loads(response.data)
        assert data["nome"] == cliente_valido["nome"]
        assert data["email"] == cliente_valido["email"]
        assert data["id"] is not None

    def test_criar_cliente_duplicado(self, client, cliente_valido):
        """Teste criar cliente duplicado (CPF/CNPJ já existe)"""
        # Criar primeiro
        response1 = client.post("/api/v1/clientes", json=cliente_valido)
        assert response1.status_code == 201

        # Tentar criar duplicado
        response2 = client.post("/api/v1/clientes", json=cliente_valido)
        assert response2.status_code == 400
        data = json.loads(response2.data)
        assert "já existe" in data["detail"].lower()

    def test_listar_clientes(self, client, cliente_valido):
        """Teste listar clientes"""
        # Criar cliente
        client.post("/api/v1/clientes", json=cliente_valido)

        # Listar
        response = client.get("/api/v1/clientes")
        assert response.status_code == 200
        data = json.loads(response.data)
        assert isinstance(data, list)
        assert len(data) == 1

    def test_obter_cliente(self, client, cliente_valido):
        """Teste obter cliente por ID"""
        # Criar cliente
        resp_create = client.post("/api/v1/clientes", json=cliente_valido)
        cliente_id = json.loads(resp_create.data)["id"]

        # Obter
        response = client.get(f"/api/v1/clientes/{cliente_id}")
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data["id"] == cliente_id
        assert data["nome"] == cliente_valido["nome"]

    def test_atualizar_cliente(self, client, cliente_valido):
        """Teste atualizar cliente"""
        # Criar cliente
        resp_create = client.post("/api/v1/clientes", json=cliente_valido)
        cliente_id = json.loads(resp_create.data)["id"]

        # Atualizar
        update_data = {"nome": "Nova Empresa XYZ"}
        response = client.put(
            f"/api/v1/clientes/{cliente_id}",
            json=update_data
        )
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data["nome"] == "Nova Empresa XYZ"

    def test_deletar_cliente(self, client, cliente_valido):
        """Teste deletar cliente (soft delete)"""
        # Criar cliente
        resp_create = client.post("/api/v1/clientes", json=cliente_valido)
        cliente_id = json.loads(resp_create.data)["id"]

        # Deletar
        response = client.delete(f"/api/v1/clientes/{cliente_id}")
        assert response.status_code == 200

        # Verificar soft delete
        resp_get = client.get(f"/api/v1/clientes/{cliente_id}")
        # Após soft delete, ainda deveria retornar 404 ou filtrar em listagem
        data = json.loads(resp_get.data)
        assert data.get("ativo") is False

    def test_consultar_credito(self, client, cliente_valido):
        """Teste consultar crédito do cliente"""
        # Criar cliente
        resp_create = client.post("/api/v1/clientes", json=cliente_valido)
        cliente_id = json.loads(resp_create.data)["id"]

        # Consultar crédito
        response = client.get(f"/api/v1/clientes/{cliente_id}/credito")
        assert response.status_code == 200
        data = json.loads(response.data)
        assert "limite" in data
        assert "disponivel" in data
