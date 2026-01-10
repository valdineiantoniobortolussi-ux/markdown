"""
Testes para API de Clientes.
"""

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from alfa_erp_backend.database import Base, get_db
from alfa_erp_backend.main import app

# Banco de dados em memória para testes
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False}
)

TestingSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


def override_get_db():
    """Override get_db para testes."""
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)


@pytest.fixture(autouse=True)
def setup():
    """Setup para cada teste."""
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


class TestClientes:
    """Testes para API de Clientes."""

    def test_health_check(self):
        """Teste de health check."""
        response = client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert data["service"] == "alfa-erp-backend"

    def test_criar_cliente(self):
        """Teste de criação de cliente."""
        response = client.post(
            "/api/v1/clientes",
            json={
                "codigo": "CLI001",
                "nome": "Empresa Teste",
                "email": "teste@empresa.com",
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
        )

        assert response.status_code == 201
        data = response.json()
        assert data["codigo"] == "CLI001"
        assert data["nome"] == "Empresa Teste"
        assert data["email"] == "teste@empresa.com"
        assert data["limite_credito"] == 10000.0
        assert data["credito_disponivel"] == 10000.0
        assert data["id"] is not None

    def test_criar_cliente_duplicado(self):
        """Teste de criação de cliente com código duplicado."""
        # Criar primeiro cliente
        client.post(
            "/api/v1/clientes",
            json={
                "codigo": "CLI001",
                "nome": "Empresa Teste",
                "email": "teste@empresa.com",
                "tipo": "PJ",
                "cpf_cnpj": "12345678000100",
                "endereco": "Rua A",
                "numero": "123",
                "bairro": "Centro",
                "cidade": "São Paulo",
                "estado": "SP",
                "cep": "01000000"
            }
        )

        # Tentar criar cliente com mesmo código
        response = client.post(
            "/api/v1/clientes",
            json={
                "codigo": "CLI001",
                "nome": "Empresa Teste 2",
                "email": "teste2@empresa.com",
                "tipo": "PJ",
                "cpf_cnpj": "98765432000100",
                "endereco": "Rua B",
                "numero": "456",
                "bairro": "Zona Leste",
                "cidade": "São Paulo",
                "estado": "SP",
                "cep": "02000000"
            }
        )

        assert response.status_code == 400

    def test_listar_clientes(self):
        """Teste de listagem de clientes."""
        # Criar cliente
        client.post(
            "/api/v1/clientes",
            json={
                "codigo": "CLI001",
                "nome": "Empresa Teste",
                "email": "teste@empresa.com",
                "tipo": "PJ",
                "cpf_cnpj": "12345678000100",
                "endereco": "Rua A",
                "numero": "123",
                "bairro": "Centro",
                "cidade": "São Paulo",
                "estado": "SP",
                "cep": "01000000"
            }
        )

        # Listar
        response = client.get("/api/v1/clientes")
        assert response.status_code == 200
        assert len(response.json()) == 1

    def test_obter_cliente(self):
        """Teste de obtenção de cliente por ID."""
        # Criar
        create_response = client.post(
            "/api/v1/clientes",
            json={
                "codigo": "CLI001",
                "nome": "Empresa Teste",
                "email": "teste@empresa.com",
                "tipo": "PJ",
                "cpf_cnpj": "12345678000100",
                "endereco": "Rua A",
                "numero": "123",
                "bairro": "Centro",
                "cidade": "São Paulo",
                "estado": "SP",
                "cep": "01000000"
            }
        )
        cliente_id = create_response.json()["id"]

        # Obter
        response = client.get(f"/api/v1/clientes/{cliente_id}")
        assert response.status_code == 200
        assert response.json()["id"] == cliente_id

    def test_atualizar_cliente(self):
        """Teste de atualização de cliente."""
        # Criar
        create_response = client.post(
            "/api/v1/clientes",
            json={
                "codigo": "CLI001",
                "nome": "Empresa Teste",
                "email": "teste@empresa.com",
                "tipo": "PJ",
                "cpf_cnpj": "12345678000100",
                "endereco": "Rua A",
                "numero": "123",
                "bairro": "Centro",
                "cidade": "São Paulo",
                "estado": "SP",
                "cep": "01000000",
                "limite_credito": 5000.0
            }
        )
        cliente_id = create_response.json()["id"]

        # Atualizar
        response = client.put(
            f"/api/v1/clientes/{cliente_id}",
            json={"limite_credito": 15000.0}
        )

        assert response.status_code == 200
        assert response.json()["limite_credito"] == 15000.0

    def test_deletar_cliente(self):
        """Teste de deleção de cliente (soft delete)."""
        # Criar
        create_response = client.post(
            "/api/v1/clientes",
            json={
                "codigo": "CLI001",
                "nome": "Empresa Teste",
                "email": "teste@empresa.com",
                "tipo": "PJ",
                "cpf_cnpj": "12345678000100",
                "endereco": "Rua A",
                "numero": "123",
                "bairro": "Centro",
                "cidade": "São Paulo",
                "estado": "SP",
                "cep": "01000000"
            }
        )
        cliente_id = create_response.json()["id"]

        # Deletar
        response = client.delete(f"/api/v1/clientes/{cliente_id}")
        assert response.status_code == 200

        # Verificar que ficou inativo
        get_response = client.get(f"/api/v1/clientes/{cliente_id}")
        assert get_response.status_code == 200
        assert get_response.json()["ativo"] is False

    def test_consultar_credito(self):
        """Teste de consulta de crédito."""
        # Criar
        create_response = client.post(
            "/api/v1/clientes",
            json={
                "codigo": "CLI001",
                "nome": "Empresa Teste",
                "email": "teste@empresa.com",
                "tipo": "PJ",
                "cpf_cnpj": "12345678000100",
                "endereco": "Rua A",
                "numero": "123",
                "bairro": "Centro",
                "cidade": "São Paulo",
                "estado": "SP",
                "cep": "01000000",
                "limite_credito": 5000.0
            }
        )
        cliente_id = create_response.json()["id"]

        # Consultar crédito
        response = client.get(f"/api/v1/clientes/{cliente_id}/credito")
        assert response.status_code == 200
        data = response.json()
        assert data["cliente_id"] == cliente_id
        assert data["limite_credito"] == 5000.0
        assert data["credito_disponivel"] == 5000.0
        assert data["utilizado"] == 0.0
