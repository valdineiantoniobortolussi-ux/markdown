"""Testes para FastAPI Clientes"""
import json

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from alfa_erp_fastapi_opt.database import Base, get_db
from alfa_erp_fastapi_opt.main import app
from alfa_erp_fastapi_opt.models.clientes import Cliente


# Database em memória para testes
SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()


Base.metadata.create_all(bind=engine)
app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)


@pytest.fixture
def cliente_valido():
    """Dados válidos para teste"""
    return {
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
        "limite_credito": 10000.0,
    }


class TestClientesAPI:
    """Testes da API"""

    def test_criar_cliente(self, cliente_valido):
        """Criar cliente"""
        response = client.post("/api/v1/clientes", json=cliente_valido)
        assert response.status_code == 201
        data = response.json()
        assert data["nome"] == cliente_valido["nome"]
        assert data["id"] is not None

    def test_listar_clientes(self, cliente_valido):
        """Listar clientes"""
        client.post("/api/v1/clientes", json=cliente_valido)
        response = client.get("/api/v1/clientes")
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        assert len(data) >= 1

    def test_obter_cliente(self, cliente_valido):
        """Obter cliente por ID"""
        resp_create = client.post("/api/v1/clientes", json=cliente_valido)
        cliente_id = resp_create.json()["id"]
        response = client.get(f"/api/v1/clientes/{cliente_id}")
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == cliente_id

    def test_atualizar_cliente(self, cliente_valido):
        """Atualizar cliente"""
        resp_create = client.post("/api/v1/clientes", json=cliente_valido)
        cliente_id = resp_create.json()["id"]
        update_data = {"nome": "Nova Empresa"}
        response = client.put(f"/api/v1/clientes/{cliente_id}", json=update_data)
        assert response.status_code == 200

    def test_deletar_cliente(self, cliente_valido):
        """Deletar cliente"""
        resp_create = client.post("/api/v1/clientes", json=cliente_valido)
        cliente_id = resp_create.json()["id"]
        response = client.delete(f"/api/v1/clientes/{cliente_id}")
        assert response.status_code == 200

    def test_consultar_credito(self, cliente_valido):
        """Consultar crédito"""
        resp_create = client.post("/api/v1/clientes", json=cliente_valido)
        cliente_id = resp_create.json()["id"]
        response = client.get(f"/api/v1/clientes/{cliente_id}/credito")
        assert response.status_code == 200
