# 📚 Tutorial Completo: Desenvolvimento e Utilização do Alfa ERP

**Versão:** 0.1.0a1  
**Data:** 9 de janeiro de 2026  
**Duração Total:** ~8 horas (pode ser feito em partes)

---

## 📖 Índice

1. [Setup Inicial (15 min)](#1-setup-inicial)
2. [Entender a Arquitetura (30 min)](#2-entender-a-arquitetura)
3. [Seu Primeiro Módulo (45 min)](#3-seu-primeiro-módulo)
4. [Conectar Banco de Dados (60 min)](#4-conectar-banco-de-dados)
5. [Implementar CRUD Completo (90 min)](#5-implementar-crud-completo)
6. [Autenticação e Segurança (45 min)](#6-autenticação-e-segurança)
7. [Testes e Validação (60 min)](#7-testes-e-validação)
8. [Deployment e Produção (45 min)](#8-deployment-e-produção)
9. [Cliente e Integração (60 min)](#9-cliente-e-integração)
10. [Troubleshooting e FAQ (30 min)](#10-troubleshooting-e-faq)

---

## 1. Setup Inicial

### 1.1 Verificar Ambiente

```powershell
# Terminal
cd c:\fenix\markitdown

# Verificar Python
python --version
# Output esperado: Python 3.12.11

# Verificar uv
uv --version
# Output esperado: uv 0.9.24 (ou superior)
```

### 1.2 Ativar Ambiente Backend

```powershell
# Backend
cd packages\alfa_erp_backend
. .venv\Scripts\Activate.ps1

# Verificar instalação
pip list | grep -i fastapi
# Output: fastapi 0.128.0
```

### 1.3 Verificar Health Check

```powershell
# Terminal 1: Rodar servidor
cd packages\alfa_erp_backend
. .venv\Scripts\Activate.ps1
uvicorn alfa_erp_backend.main:app --reload --port 8000

# Terminal 2: Testar
curl http://127.0.0.1:8000/health

# Output esperado:
# {"status":"healthy","service":"alfa-erp-backend"}
```

✅ **Setup Verificado!**

---

## 2. Entender a Arquitetura

### 2.1 Diagrama de Camadas

```
┌─────────────────────────────────────────────────┐
│              Cliente (Web/Mobile)               │
└────────────────────┬────────────────────────────┘
                     │ HTTP/REST
┌────────────────────▼────────────────────────────┐
│           FastAPI Application                   │
│  ┌──────────────────────────────────────────┐   │
│  │  Routes (main.py)                        │   │
│  │  GET /api/v1/vendas                      │   │
│  │  POST /api/v1/vendas                     │   │
│  └────────────────┬─────────────────────────┘   │
│                   │                             │
│  ┌────────────────▼─────────────────────────┐   │
│  │  Services (lógica de negócio)            │   │
│  │  venda_service.py                        │   │
│  │  - Calcular impostos                     │   │
│  │  - Validar estoque                       │   │
│  └────────────────┬─────────────────────────┘   │
│                   │                             │
│  ┌────────────────▼─────────────────────────┐   │
│  │  Models (banco de dados)                 │   │
│  │  class Venda(Base):                      │   │
│  │  - id, numero, valor, cliente_id        │   │
│  └────────────────┬─────────────────────────┘   │
└────────────────────┼────────────────────────────┘
                     │ SQL
┌────────────────────▼────────────────────────────┐
│           PostgreSQL Database                   │
│  - tabela vendas                                │
│  - tabela itens_venda                           │
│  - tabela clientes                              │
└─────────────────────────────────────────────────┘
```

### 2.2 Estrutura de Diretórios

```
packages/alfa_erp_backend/
├── src/alfa_erp_backend/
│   ├── __init__.py                 # Importa app
│   ├── main.py                     # FastAPI app
│   ├── config.py                   # Configurações
│   ├── database.py                 # Conexão BD
│   │
│   ├── models/                     # 32 módulos
│   │   ├── vendas.py               # Modelo Venda
│   │   ├── clientes.py             # Modelo Cliente
│   │   ├── estoque.py              # Modelo Produto
│   │   └── ...                     # Outros módulos
│   │
│   ├── schemas/                    # Validação Pydantic
│   │   ├── vendas.py               # Schema Venda
│   │   ├── clientes.py             # Schema Cliente
│   │   └── ...
│   │
│   ├── routes/                     # Endpoints
│   │   ├── vendas.py               # GET/POST vendas
│   │   ├── clientes.py             # GET/POST clientes
│   │   └── ...
│   │
│   ├── services/                   # Lógica de negócio
│   │   ├── vendas_service.py       # Lógica vendas
│   │   ├── clientes_service.py     # Lógica clientes
│   │   └── ...
│   │
│   └── utils/                      # Utilitários
│       ├── auth.py                 # Autenticação
│       ├── validators.py           # Validações
│       └── exceptions.py           # Erros customizados
│
└── tests/                          # Testes
    ├── test_vendas.py
    ├── test_clientes.py
    └── ...
```

### 2.3 Fluxo de uma Requisição

```
1. Cliente faz requisição
   POST /api/v1/vendas
   {
     "numero": "V001",
     "cliente_id": 1,
     "itens": [...]
   }

2. FastAPI recebe em routes/vendas.py
   @app.post("/api/v1/vendas")
   async def criar_venda(venda: VendaSchema):

3. Valida schema (Pydantic)
   - numero não vazio?
   - cliente_id válido?
   - itens têm preço?

4. Chama service (lógica)
   venda_service.criar_venda(venda)
   - Calcula total
   - Aplica impostos
   - Atualiza estoque

5. Insere no banco via model
   db.add(venda_model)
   db.commit()

6. Retorna resposta
   {
     "id": 123,
     "numero": "V001",
     "status": "criada"
   }
```

---

## 3. Seu Primeiro Módulo

### 3.1 Criar Módulo de Clientes

Vamos criar um módulo completo do zero.

#### Passo 1: Criar Model (Banco de Dados)

**Arquivo:** `src/alfa_erp_backend/models/clientes.py`

```python
"""
Modelo de Clientes.
"""

from datetime import datetime
from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class Cliente(Base):
    """Modelo de Cliente."""
    
    __tablename__ = "clientes"
    
    # Identificadores
    id = Column(Integer, primary_key=True, index=True)
    codigo = Column(String(20), unique=True, index=True, nullable=False)
    
    # Dados Básicos
    nome = Column(String(255), nullable=False)
    email = Column(String(255), unique=True, index=True, nullable=False)
    telefone = Column(String(20), nullable=True)
    
    # Dados Comerciais
    tipo = Column(String(20), default="PJ")  # PF ou PJ
    cpf_cnpj = Column(String(20), unique=True, nullable=False)
    inscricao_estadual = Column(String(20), nullable=True)
    
    # Localização
    endereco = Column(String(255), nullable=False)
    numero = Column(String(10), nullable=False)
    complemento = Column(String(255), nullable=True)
    bairro = Column(String(100), nullable=False)
    cidade = Column(String(100), nullable=False)
    estado = Column(String(2), nullable=False)
    cep = Column(String(10), nullable=False)
    
    # Dados Comerciais Detalhados
    limite_credito = Column(Float, default=0.0)
    dias_pagamento = Column(Integer, default=30)
    vendedor_id = Column(Integer, nullable=True)  # FK para usuário
    
    # Controle
    ativo = Column(Boolean, default=True)
    credito_disponivel = Column(Float, default=0.0)
    
    # Auditoria
    criado_em = Column(DateTime, default=datetime.utcnow)
    atualizado_em = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f"<Cliente {self.codigo}: {self.nome}>"
```

#### Passo 2: Criar Schema (Validação)

**Arquivo:** `src/alfa_erp_backend/schemas/clientes.py`

```python
"""
Schema de validação para Clientes.
"""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel, EmailStr, Field

class ClienteBase(BaseModel):
    """Base de dados de Cliente."""
    nome: str = Field(..., min_length=3, max_length=255)
    email: EmailStr
    telefone: Optional[str] = None
    tipo: str = Field(default="PJ", pattern="^(PF|PJ)$")
    cpf_cnpj: str = Field(..., min_length=11)
    inscricao_estadual: Optional[str] = None
    endereco: str
    numero: str
    complemento: Optional[str] = None
    bairro: str
    cidade: str
    estado: str = Field(..., min_length=2, max_length=2)
    cep: str
    limite_credito: float = Field(default=0.0, ge=0)
    dias_pagamento: int = Field(default=30, ge=1)
    ativo: bool = True

class ClienteCreate(ClienteBase):
    """Dados para criar Cliente."""
    codigo: str = Field(..., min_length=1, max_length=20)

class ClienteUpdate(BaseModel):
    """Dados para atualizar Cliente."""
    nome: Optional[str] = None
    email: Optional[EmailStr] = None
    telefone: Optional[str] = None
    limite_credito: Optional[float] = None
    ativo: Optional[bool] = None

class ClienteResponse(ClienteBase):
    """Cliente para retornar ao cliente."""
    id: int
    codigo: str
    credito_disponivel: float
    criado_em: datetime
    atualizado_em: datetime
    
    class Config:
        from_attributes = True
```

#### Passo 3: Criar Service (Lógica de Negócio)

**Arquivo:** `src/alfa_erp_backend/services/clientes_service.py`

```python
"""
Serviço de Clientes - Lógica de negócio.
"""

from typing import List, Optional
from sqlalchemy.orm import Session
from ..models.clientes import Cliente
from ..schemas.clientes import ClienteCreate, ClienteUpdate
from ..utils.exceptions import ClienteNaoEncontradoError, ClienteJaExisteError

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
        ativo: bool = True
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
```

#### Passo 4: Criar Rotas (Endpoints API)

**Arquivo:** `src/alfa_erp_backend/routes/clientes.py`

```python
"""
Rotas para Clientes - Endpoints REST.
"""

from typing import List
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from ..database import get_db
from ..schemas.clientes import ClienteCreate, ClienteUpdate, ClienteResponse
from ..services.clientes_service import ClienteService
from ..utils.exceptions import ClienteNaoEncontradoError, ClienteJaExisteError

router = APIRouter(
    prefix="/api/v1/clientes",
    tags=["Clientes"]
)

@router.post("", response_model=ClienteResponse, status_code=201)
async def criar_cliente(
    cliente_data: ClienteCreate,
    db: Session = Depends(get_db)
):
    """
    Criar novo cliente.
    
    Exemplo:
    ```json
    {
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
        "limite_credito": 10000.0
    }
    ```
    """
    try:
        return ClienteService.criar_cliente(db, cliente_data)
    except ClienteJaExisteError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/{cliente_id}", response_model=ClienteResponse)
async def obter_cliente(
    cliente_id: int,
    db: Session = Depends(get_db)
):
    """Obter cliente por ID."""
    try:
        return ClienteService.obter_cliente(db, cliente_id)
    except ClienteNaoEncontradoError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.get("", response_model=List[ClienteResponse])
async def listar_clientes(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    ativo: bool = Query(True),
    db: Session = Depends(get_db)
):
    """
    Listar clientes com paginação.
    
    Parâmetros:
    - skip: Número de registros a pular (padrão: 0)
    - limit: Número de registros a retornar (padrão: 10, máx: 100)
    - ativo: Filtrar apenas clientes ativos (padrão: true)
    """
    return ClienteService.listar_clientes(db, skip, limit, ativo)

@router.put("/{cliente_id}", response_model=ClienteResponse)
async def atualizar_cliente(
    cliente_id: int,
    cliente_data: ClienteUpdate,
    db: Session = Depends(get_db)
):
    """Atualizar dados do cliente."""
    try:
        return ClienteService.atualizar_cliente(db, cliente_id, cliente_data)
    except ClienteNaoEncontradoError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.delete("/{cliente_id}")
async def deletar_cliente(
    cliente_id: int,
    db: Session = Depends(get_db)
):
    """Deletar cliente (soft delete)."""
    try:
        return ClienteService.deletar_cliente(db, cliente_id)
    except ClienteNaoEncontradoError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.get("/{cliente_id}/credito")
async def consultar_credito(
    cliente_id: int,
    db: Session = Depends(get_db)
):
    """Consultar crédito disponível do cliente."""
    try:
        return ClienteService.consultar_credito(db, cliente_id)
    except ClienteNaoEncontradoError as e:
        raise HTTPException(status_code=404, detail=str(e))
```

#### Passo 5: Adicionar Exceções Customizadas

**Arquivo:** `src/alfa_erp_backend/utils/exceptions.py`

```python
"""
Exceções customizadas do Alfa ERP.
"""

class AlfaERPException(Exception):
    """Exceção base do Alfa ERP."""
    pass

class ClienteNaoEncontradoError(AlfaERPException):
    """Cliente não encontrado."""
    pass

class ClienteJaExisteError(AlfaERPException):
    """Cliente já existe."""
    pass

class EstoqueInsuficienteError(AlfaERPException):
    """Estoque insuficiente."""
    pass

class CreditoInsuficienteError(AlfaERPException):
    """Crédito insuficiente."""
    pass

class ValidationError(AlfaERPException):
    """Erro de validação."""
    pass
```

#### Passo 6: Registrar Rotas no main.py

**Arquivo:** `src/alfa_erp_backend/main.py`

```python
"""
Aplicação principal do Alfa ERP Backend.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routes import clientes  # Adicionar esta linha

app = FastAPI(
    title="Alfa ERP Backend API",
    description="Sistema ERP modular com 32 módulos de negócio",
    version="0.1.0a1",
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Registrar rotas
app.include_router(clientes.router)  # Adicionar esta linha

@app.get("/health")
async def health_check():
    """Health check."""
    return {"status": "healthy", "service": "alfa-erp-backend"}

@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "message": "Alfa ERP Backend API",
        "version": "0.1.0a1",
        "docs": "/docs",
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
```

### 3.2 Testar Seu Módulo

```powershell
# Terminal 1: Rodar servidor
cd packages\alfa_erp_backend
. .venv\Scripts\Activate.ps1
uvicorn alfa_erp_backend.main:app --reload

# Terminal 2: Testar API
$headers = @{"Content-Type" = "application/json"}
$body = @{
    codigo = "CLI001"
    nome = "Empresa XYZ"
    email = "contato@xyz.com"
    tipo = "PJ"
    cpf_cnpj = "12345678000100"
    endereco = "Rua A"
    numero = "123"
    bairro = "Centro"
    cidade = "São Paulo"
    estado = "SP"
    cep = "01000000"
    limite_credito = 10000
} | ConvertTo-Json

Invoke-RestMethod -Method Post `
  -Uri "http://127.0.0.1:8000/api/v1/clientes" `
  -Headers $headers `
  -Body $body

# Output esperado:
# {
#   "id": 1,
#   "codigo": "CLI001",
#   "nome": "Empresa XYZ",
#   ...
# }
```

✅ **Seu primeiro módulo está funcionando!**

---

## 4. Conectar Banco de Dados

### 4.1 Instalar PostgreSQL

Opção 1: Docker (recomendado)
```bash
docker run --name alfa-erp-db \
  -e POSTGRES_USER=alfa_erp \
  -e POSTGRES_PASSWORD=senha123 \
  -e POSTGRES_DB=alfa_erp \
  -p 5432:5432 \
  postgres:14-alpine
```

Opção 2: Instalação local
- Baixar de https://www.postgresql.org/download/
- Instalar
- Criar banco: `createdb -U postgres alfa_erp`

### 4.2 Configurar Conexão

**Arquivo:** `src/alfa_erp_backend/config.py`

```python
"""
Configurações do Alfa ERP.
"""

import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    """Configurações da aplicação."""
    
    # Database
    DATABASE_URL: str = os.getenv(
        "DATABASE_URL",
        "postgresql://alfa_erp:senha123@localhost/alfa_erp"
    )
    
    # API
    API_VERSION: str = "v1"
    DEBUG: bool = os.getenv("DEBUG", "True") == "True"
    
    # Security
    SECRET_KEY: str = os.getenv(
        "SECRET_KEY",
        "sua-chave-secreta-aqui-mude-em-producao"
    )
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    class Config:
        env_file = ".env"

settings = Settings()
```

**Arquivo:** `src/alfa_erp_backend/database.py`

```python
"""
Configuração de banco de dados.
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from .config import settings

# Criar engine
engine = create_engine(
    settings.DATABASE_URL,
    echo=settings.DEBUG
)

# Session factory
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

def get_db():
    """Dependência para obter sessão do banco."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def criar_tabelas():
    """Criar todas as tabelas."""
    from .models import clientes
    clientes.Base.metadata.create_all(bind=engine)

if __name__ == "__main__":
    criar_tabelas()
    print("✅ Tabelas criadas com sucesso!")
```

### 4.3 Criar Tabelas

```powershell
cd packages\alfa_erp_backend
. .venv\Scripts\Activate.ps1
python -m alfa_erp_backend.database
# Output: ✅ Tabelas criadas com sucesso!
```

### 4.4 Testar Conexão

```powershell
cd packages\alfa_erp_backend
. .venv\Scripts\Activate.ps1
python -c "
from alfa_erp_backend.database import engine
from sqlalchemy import text

with engine.connect() as conn:
    result = conn.execute(text('SELECT 1'))
    print('✅ Conexão com banco de dados OK!')
"
```

---

## 5. Implementar CRUD Completo

### 5.1 Criar Teste de API

**Arquivo:** `tests/test_clientes_api.py`

```python
"""
Testes para API de Clientes.
"""

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from alfa_erp_backend.main import app
from alfa_erp_backend.database import get_db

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
    from alfa_erp_backend.models.clientes import Base
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)

def test_criar_cliente():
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
            "cep": "01000000"
        }
    )
    
    assert response.status_code == 201
    data = response.json()
    assert data["codigo"] == "CLI001"
    assert data["nome"] == "Empresa Teste"

def test_listar_clientes():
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

def test_obter_cliente():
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
```

### 5.2 Rodar Testes

```powershell
cd packages\alfa_erp_backend
. .venv\Scripts\Activate.ps1
pip install pytest
pytest tests/test_clientes_api.py -v

# Output esperado:
# test_clientes_api.py::test_criar_cliente PASSED        [ 33%]
# test_clientes_api.py::test_listar_clientes PASSED      [ 66%]
# test_clientes_api.py::test_obter_cliente PASSED        [100%]
```

---

## 6. Autenticação e Segurança

### 6.1 Implementar JWT

**Arquivo:** `src/alfa_erp_backend/utils/auth.py`

```python
"""
Autenticação e segurança.
"""

from datetime import datetime, timedelta
from typing import Optional
from jose import JWTError, jwt
from passlib.context import CryptContext
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from ..config import settings

# Contexto de criptografia
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# OAuth2 scheme
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

def hash_password(password: str) -> str:
    """Hash de senha."""
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verificar senha."""
    return pwd_context.verify(plain_password, hashed_password)

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    """Criar token de acesso."""
    to_encode = data.copy()
    
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(
            minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
        )
    
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(
        to_encode, 
        settings.SECRET_KEY, 
        algorithm=settings.ALGORITHM
    )
    
    return encoded_jwt

async def get_current_user(token: str = Depends(oauth2_scheme)) -> dict:
    """Obter usuário atual do token."""
    credential_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Credenciais inválidas",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    try:
        payload = jwt.decode(
            token, 
            settings.SECRET_KEY, 
            algorithms=[settings.ALGORITHM]
        )
        username: str = payload.get("sub")
        if username is None:
            raise credential_exception
    except JWTError:
        raise credential_exception
    
    return {"username": username}
```

### 6.2 Adicionar Rota de Login

**Arquivo:** `src/alfa_erp_backend/routes/auth.py`

```python
"""
Rotas de autenticação.
"""

from datetime import timedelta
from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel
from ..utils.auth import (
    hash_password, 
    verify_password, 
    create_access_token
)
from ..config import settings

router = APIRouter(prefix="/api/v1/auth", tags=["Autenticação"])

class LoginRequest(BaseModel):
    """Dados para login."""
    username: str
    password: str

class LoginResponse(BaseModel):
    """Resposta de login."""
    access_token: str
    token_type: str = "bearer"

@router.post("/login", response_model=LoginResponse)
async def login(credentials: LoginRequest):
    """
    Realizar login e obter token.
    
    Exemplo:
    ```json
    {
        "username": "admin",
        "password": "senha123"
    }
    ```
    """
    # Aqui você buscaria no banco de dados
    # Este é apenas um exemplo
    if credentials.username == "admin" and credentials.password == "admin123":
        access_token = create_access_token(
            data={"sub": credentials.username}
        )
        return LoginResponse(access_token=access_token)
    
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Credenciais inválidas"
    )
```

### 6.3 Proteger Endpoints

**Arquivo:** `src/alfa_erp_backend/routes/clientes_protegido.py`

```python
"""
Rotas protegidas de clientes com autenticação.
"""

from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..schemas.clientes import ClienteResponse
from ..services.clientes_service import ClienteService
from ..utils.auth import get_current_user
from ..utils.exceptions import ClienteNaoEncontradoError

router = APIRouter(
    prefix="/api/v1/clientes",
    tags=["Clientes Protegidos"]
)

@router.get("", response_model=List[ClienteResponse])
async def listar_clientes(
    skip: int = 0,
    limit: int = 10,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Listar clientes (requer autenticação)."""
    print(f"Usuário: {current_user['username']}")
    return ClienteService.listar_clientes(db, skip, limit)
```

---

## 7. Testes e Validação

### 7.1 Estrutura de Testes

```
tests/
├── __init__.py
├── conftest.py                 # Fixtures comuns
├── test_clientes_unit.py       # Testes unitários
├── test_clientes_api.py        # Testes de API
├── test_vendas_unit.py
├── test_vendas_api.py
└── test_integration.py         # Testes de integração
```

### 7.2 Fixtures Compartilhadas

**Arquivo:** `tests/conftest.py`

```python
"""
Fixtures compartilhadas para testes.
"""

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from fastapi.testclient import TestClient

from alfa_erp_backend.main import app
from alfa_erp_backend.database import get_db
from alfa_erp_backend.models.clientes import Base

# Banco de testes em memória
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

@pytest.fixture
def db():
    """Fixture do banco de dados."""
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    yield db
    db.close()
    Base.metadata.drop_all(bind=engine)

@pytest.fixture
def client(db):
    """Fixture do cliente de teste."""
    def override_get_db():
        yield db
    
    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app)
    app.dependency_overrides.clear()
```

### 7.3 Rodar Suite Completa de Testes

```powershell
cd packages\alfa_erp_backend
. .venv\Scripts\Activate.ps1

# Rodar todos os testes com cobertura
pytest tests/ -v --cov=alfa_erp_backend --cov-report=html

# Output esperado:
# tests/test_clientes_api.py::test_criar_cliente PASSED           [25%]
# tests/test_clientes_api.py::test_listar_clientes PASSED         [50%]
# tests/test_clientes_api.py::test_obter_cliente PASSED           [75%]
# tests/test_clientes_api.py::test_deletar_cliente PASSED         [100%]
#
# ====== 4 passed in 0.23s ======
# Coverage: 87%
```

---

## 8. Deployment e Produção

### 8.1 Arquivo de Configuração em Produção

**Arquivo:** `.env.production`

```bash
# Database
DATABASE_URL=postgresql://user:password@prod-db:5432/alfa_erp

# API
DEBUG=False
API_VERSION=v1

# Security
SECRET_KEY=sua-chave-secreta-super-segura-aqui
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Redis
REDIS_URL=redis://localhost:6379

# Logging
LOG_LEVEL=INFO
```

### 8.2 Dockerfile

**Arquivo:** `Dockerfile`

```dockerfile
# Stage 1: Build
FROM python:3.12-slim as builder

WORKDIR /app

# Instalar uv
RUN pip install uv

# Copiar arquivos de dependência
COPY packages/alfa_erp_backend/pyproject.toml ./

# Criar environment
RUN uv venv
RUN . .venv/bin/activate && uv pip install -e .

# Stage 2: Runtime
FROM python:3.12-slim

WORKDIR /app

# Copiar venv do builder
COPY --from=builder /app/.venv .venv

# Copiar código
COPY packages/alfa_erp_backend ./src

# Expor porta
EXPOSE 8000

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD python -c "import requests; requests.get('http://localhost:8000/health')"

# Rodar app
CMD [".venv/bin/uvicorn", "alfa_erp_backend.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### 8.3 Docker Compose para Ambiente Completo

**Arquivo:** `docker-compose.yml`

```yaml
version: '3.8'

services:
  # PostgreSQL
  postgres:
    image: postgres:14-alpine
    environment:
      POSTGRES_USER: alfa_erp
      POSTGRES_PASSWORD: ${DB_PASSWORD}
      POSTGRES_DB: alfa_erp
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data

  # Redis
  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"

  # Backend API
  backend:
    build:
      context: .
      dockerfile: Dockerfile
    environment:
      DATABASE_URL: postgresql://alfa_erp:${DB_PASSWORD}@postgres:5432/alfa_erp
      REDIS_URL: redis://redis:6379
      DEBUG: "False"
    ports:
      - "8000:8000"
    depends_on:
      - postgres
      - redis

  # Admin API
  admin:
    build:
      context: .
      dockerfile: packages/alfa_erp_backend_retaguarda_sh/Dockerfile
    environment:
      DATABASE_URL: postgresql://alfa_erp:${DB_PASSWORD}@postgres:5432/alfa_erp
      REDIS_URL: redis://redis:6379
      DEBUG: "False"
    ports:
      - "8001:8001"
    depends_on:
      - postgres
      - redis

volumes:
  postgres_data:
```

### 8.4 Deploy com Docker Compose

```powershell
# Build
docker-compose build

# Rodar
docker-compose up -d

# Verificar status
docker-compose ps

# Ver logs
docker-compose logs -f backend

# Parar
docker-compose down
```

---

## 9. Cliente e Integração

### 9.1 Cliente Python

**Arquivo:** `scripts/cliente_erp.py`

```python
"""
Cliente Python para integração com Alfa ERP.
"""

import requests
from typing import Dict, List, Optional

class ClienteAlphaERP:
    """Cliente para integrar com Alfa ERP."""
    
    def __init__(self, base_url: str = "http://127.0.0.1:8000", token: Optional[str] = None):
        """Inicializar cliente."""
        self.base_url = base_url
        self.token = token
        self.headers = {"Authorization": f"Bearer {token}"} if token else {}
    
    def autenticar(self, username: str, password: str) -> str:
        """Autenticar e obter token."""
        response = requests.post(
            f"{self.base_url}/api/v1/auth/login",
            json={"username": username, "password": password}
        )
        response.raise_for_status()
        self.token = response.json()["access_token"]
        self.headers = {"Authorization": f"Bearer {self.token}"}
        return self.token
    
    # Métodos para Clientes
    
    def criar_cliente(self, dados: Dict) -> Dict:
        """Criar novo cliente."""
        response = requests.post(
            f"{self.base_url}/api/v1/clientes",
            json=dados,
            headers=self.headers
        )
        response.raise_for_status()
        return response.json()
    
    def listar_clientes(self, skip: int = 0, limit: int = 10) -> List[Dict]:
        """Listar clientes."""
        response = requests.get(
            f"{self.base_url}/api/v1/clientes",
            params={"skip": skip, "limit": limit},
            headers=self.headers
        )
        response.raise_for_status()
        return response.json()
    
    def obter_cliente(self, cliente_id: int) -> Dict:
        """Obter cliente por ID."""
        response = requests.get(
            f"{self.base_url}/api/v1/clientes/{cliente_id}",
            headers=self.headers
        )
        response.raise_for_status()
        return response.json()
    
    def atualizar_cliente(self, cliente_id: int, dados: Dict) -> Dict:
        """Atualizar cliente."""
        response = requests.put(
            f"{self.base_url}/api/v1/clientes/{cliente_id}",
            json=dados,
            headers=self.headers
        )
        response.raise_for_status()
        return response.json()
    
    def deletar_cliente(self, cliente_id: int) -> Dict:
        """Deletar cliente."""
        response = requests.delete(
            f"{self.base_url}/api/v1/clientes/{cliente_id}",
            headers=self.headers
        )
        response.raise_for_status()
        return response.json()

# Exemplo de uso
if __name__ == "__main__":
    # Criar cliente
    erp = ClienteAlphaERP()
    
    # Autenticar
    erp.autenticar("admin", "admin123")
    
    # Criar cliente
    novo_cliente = erp.criar_cliente({
        "codigo": "CLI002",
        "nome": "Empresa ABC",
        "email": "contato@abc.com",
        "tipo": "PJ",
        "cpf_cnpj": "98765432000100",
        "endereco": "Av B",
        "numero": "456",
        "bairro": "Zona Leste",
        "cidade": "São Paulo",
        "estado": "SP",
        "cep": "02000000",
        "limite_credito": 5000.0
    })
    
    print(f"✅ Cliente criado: {novo_cliente['id']}")
    
    # Listar clientes
    clientes = erp.listar_clientes()
    print(f"✅ Total de clientes: {len(clientes)}")
    
    # Obter cliente
    cliente = erp.obter_cliente(novo_cliente['id'])
    print(f"✅ Cliente: {cliente['nome']}")
```

### 9.2 Cliente JavaScript/TypeScript

```typescript
// cliente_erp.ts
class ClienteAlphaERP {
  private baseUrl: string;
  private token: string | null = null;

  constructor(baseUrl: string = "http://127.0.0.1:8000") {
    this.baseUrl = baseUrl;
  }

  async autenticar(username: string, password: string): Promise<string> {
    const response = await fetch(`${this.baseUrl}/api/v1/auth/login`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ username, password })
    });
    
    const data = await response.json();
    this.token = data.access_token;
    return this.token;
  }

  private getHeaders() {
    const headers: any = { 'Content-Type': 'application/json' };
    if (this.token) {
      headers['Authorization'] = `Bearer ${this.token}`;
    }
    return headers;
  }

  async criarCliente(dados: any): Promise<any> {
    const response = await fetch(`${this.baseUrl}/api/v1/clientes`, {
      method: 'POST',
      headers: this.getHeaders(),
      body: JSON.stringify(dados)
    });
    return response.json();
  }

  async listarClientes(skip: number = 0, limit: number = 10): Promise<any[]> {
    const response = await fetch(
      `${this.baseUrl}/api/v1/clientes?skip=${skip}&limit=${limit}`,
      { headers: this.getHeaders() }
    );
    return response.json();
  }
}

// Uso
const erp = new ClienteAlphaERP();
await erp.autenticar("admin", "admin123");
const clientes = await erp.listarClientes();
console.log(clientes);
```

---

## 10. Troubleshooting e FAQ

### 10.1 Problemas Comuns

#### ❌ Erro: "ModuleNotFoundError: No module named 'alfa_erp_backend'"

**Solução:**
```powershell
cd packages\alfa_erp_backend
. .venv\Scripts\Activate.ps1
uv pip install -e .
```

#### ❌ Erro: "Connection refused - PostgreSQL"

**Solução:**
```powershell
# Verificar se PostgreSQL está rodando
docker ps | grep postgres

# Se não estiver, iniciar:
docker run --name alfa-erp-db \
  -e POSTGRES_USER=alfa_erp \
  -e POSTGRES_PASSWORD=senha123 \
  -e POSTGRES_DB=alfa_erp \
  -p 5432:5432 \
  postgres:14-alpine
```

#### ❌ Erro: "Port 8000 already in use"

**Solução:**
```powershell
# Encontrar processo usando porta
netstat -ano | findstr :8000

# Matar processo (substituir PID)
taskkill /PID <PID> /F

# Ou usar porta diferente
uvicorn alfa_erp_backend.main:app --port 8002
```

### 10.2 Performance

#### Como melhorar performance?

1. **Ativar cache Redis:**
```python
from redis import Redis
redis_client = Redis(host='localhost', port=6379)
```

2. **Adicionar índices no banco:**
```python
class Cliente(Base):
    __tablename__ = "clientes"
    id = Column(Integer, primary_key=True, index=True)  # Index automático
    email = Column(String, index=True)  # Adicionar índice
```

3. **Usar paginação:**
```python
@app.get("/api/v1/clientes")
async def listar(skip: int = 0, limit: int = 10):
    return db.query(Cliente).offset(skip).limit(limit).all()
```

### 10.3 FAQ

**P: Como adicionar novo módulo?**

R: Siga o processo 3 (Seu Primeiro Módulo) com os passos:
1. Criar model
2. Criar schema
3. Criar service
4. Criar routes
5. Registrar em main.py

**P: Como fazer relacionamento entre módulos?**

R: Use Foreign Keys:
```python
class Venda(Base):
    cliente_id = Column(Integer, ForeignKey("clientes.id"))
    cliente = relationship("Cliente")
```

**P: Como implementar paginação?**

R: Use skip e limit:
```python
@app.get("/api/v1/items")
async def listar(skip: int = 0, limit: int = 10):
    return db.query(Item).offset(skip).limit(limit).all()
```

**P: Como adicionar validações customizadas?**

R: Use Pydantic validators:
```python
from pydantic import field_validator

class ClienteCreate(BaseModel):
    cpf_cnpj: str
    
    @field_validator('cpf_cnpj')
    def validar_cpf_cnpj(cls, v):
        if len(v) < 11:
            raise ValueError('CPF/CNPJ inválido')
        return v
```

**P: Como implementar soft delete?**

R: Use campo booleano:
```python
class Cliente(Base):
    ativo = Column(Boolean, default=True)

# Deletar
cliente.ativo = False
db.commit()

# Listar apenas ativos
db.query(Cliente).filter(Cliente.ativo == True).all()
```

**P: Como fazer deploy?**

R: Veja seção 8 (Deployment e Produção) com Docker Compose.

---

## 📝 Checklist de Desenvolvimento

Use este checklist para garantir qualidade:

- [ ] Criou Model (banco de dados)
- [ ] Criou Schema (validação)
- [ ] Criou Service (lógica)
- [ ] Criou Routes (endpoints)
- [ ] Registrou rotas em main.py
- [ ] Testou manualmente em /docs
- [ ] Criou testes unitários
- [ ] Criou testes de integração
- [ ] Documentou endpoints
- [ ] Adicionou tratamento de erros
- [ ] Adicionou logging
- [ ] Performance testada
- [ ] Segurança revisada

---

## 🎓 Próximos Passos

1. **Implementar os 31 módulos restantes** seguindo o padrão do módulo de Clientes
2. **Conectar Frontend** usando o cliente JavaScript/TypeScript
3. **Adicionar relatórios** e analytics
4. **Deploy em produção** com Docker
5. **Monitoramento** com Prometheus + Grafana
6. **Capítulos da tese** com casos de uso reais

---

## 📚 Recursos Adicionais

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [SQLAlchemy ORM](https://docs.sqlalchemy.org/)
- [Pydantic Validation](https://docs.pydantic.dev/)
- [PostgreSQL Docs](https://www.postgresql.org/docs/)
- [Docker Docs](https://docs.docker.com/)
- [JWT Auth](https://auth0.com/learn/json-web-tokens)

---

## 💡 Dicas Importantes

✅ **Sempre use variáveis de ambiente** para dados sensíveis  
✅ **Escreva testes** enquanto desenvolve  
✅ **Use type hints** em todo o código  
✅ **Documente endpoints** com docstrings  
✅ **Faça commits frequentes** no Git  
✅ **Use branches** para features novas  
✅ **Code review** antes de merge  
✅ **Monitore logs** em produção  

---

**Parabéns! Você agora tem as ferramentas para desenvolver uma aplicação ERP profissional! 🚀**

Qualquer dúvida, consulte a documentação do projeto ou execute:
```powershell
python scripts/manage_environments.py help
```
