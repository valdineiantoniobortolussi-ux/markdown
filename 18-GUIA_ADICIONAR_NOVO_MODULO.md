# 📦 GUIA ADICIONAR NOVO MÓDULO — Passo-a-Passo Detalhado

**Data:** 10 de janeiro de 2026  
**Objetivo:** Expandir o ERP com novos módulos seguindo o padrão estabelecido

---

## 🎯 Exemplo: Adicionar Módulo "Produtos"

Vamos usar "Produtos" como exemplo para mostrar como adicionar um novo módulo completo.

---

## 📋 Pré-requisitos

Você deve ter:
- ✅ Python 3.12.11 ativado
- ✅ Projetos Flask e FastAPI clonados
- ✅ Dependências instaladas (`uv pip install -e .`)
- ✅ MySQL rodando (se usar banco real)

---

## PASSO 1️⃣: Planejar o Módulo

### Definir campos do modelo

```
Tabela: PRODUTOS
├── id (PK, AUTO_INCREMENT)
├── codigo (VARCHAR 50, UNIQUE)
├── nome (VARCHAR 200)
├── descricao (TEXT)
├── categoria_id (FK → CATEGORIAS)
├── preco_custo (DECIMAL 10,2)
├── preco_venda (DECIMAL 10,2)
├── estoque_minimo (INT)
├── estoque_atual (INT)
├── sku (VARCHAR 50, UNIQUE)
├── ativo (BOOLEAN)
├── data_cadastro (TIMESTAMP)
├── data_atualizacao (TIMESTAMP)
└── deletado (BOOLEAN) ← soft delete
```

### Definir operações CRUD

```
CREATE (POST)   → /api/v1/produtos
READ (GET)      → /api/v1/produtos, /api/v1/produtos/{id}
UPDATE (PUT)    → /api/v1/produtos/{id}
DELETE (DELETE) → /api/v1/produtos/{id}
CUSTOM          → /api/v1/produtos/{id}/estoque (GET)
```

---

## PASSO 2️⃣: Criar Modelo ORM (Flask)

### Arquivo: `packages/alfa_erp_flask/src/alfa_erp_flask/models/produtos.py`

```python
from datetime import datetime
from decimal import Decimal
from alfa_erp_flask.database import db


class Produto(db.Model):
    """Model para Produtos do ERP"""
    
    __tablename__ = 'produtos'
    
    id = db.Column(db.Integer, primary_key=True)
    codigo = db.Column(db.String(50), unique=True, nullable=False, index=True)
    nome = db.Column(db.String(200), nullable=False)
    descricao = db.Column(db.Text)
    categoria_id = db.Column(db.Integer, db.ForeignKey('categorias.id'))
    preco_custo = db.Column(db.Numeric(10, 2), nullable=False, default=0.00)
    preco_venda = db.Column(db.Numeric(10, 2), nullable=False, default=0.00)
    estoque_minimo = db.Column(db.Integer, default=0)
    estoque_atual = db.Column(db.Integer, default=0)
    sku = db.Column(db.String(50), unique=True)
    ativo = db.Column(db.Boolean, default=True, index=True)
    data_cadastro = db.Column(db.DateTime, default=datetime.utcnow)
    data_atualizacao = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    deletado = db.Column(db.Boolean, default=False)
    
    def to_dict(self):
        """Converter para dicionário"""
        return {
            'id': self.id,
            'codigo': self.codigo,
            'nome': self.nome,
            'descricao': self.descricao,
            'categoria_id': self.categoria_id,
            'preco_custo': float(self.preco_custo),
            'preco_venda': float(self.preco_venda),
            'estoque_minimo': self.estoque_minimo,
            'estoque_atual': self.estoque_atual,
            'sku': self.sku,
            'ativo': self.ativo,
            'margem_lucro': float((self.preco_venda - self.preco_custo) / self.preco_custo * 100) if self.preco_custo else 0,
            'data_cadastro': self.data_cadastro.isoformat() if self.data_cadastro else None,
            'data_atualizacao': self.data_atualizacao.isoformat() if self.data_atualizacao else None,
        }
    
    def __repr__(self):
        return f'<Produto {self.codigo} - {self.nome}>'
```

---

## PASSO 3️⃣: Criar Schema Pydantic (igual para ambos)

### Arquivo: `packages/alfa_erp_flask/src/alfa_erp_flask/schemas/produtos.py`

```python
from pydantic import BaseModel, Field, field_validator
from typing import Optional
from datetime import datetime
from decimal import Decimal


class ProdutoCreate(BaseModel):
    """Schema para criar produto"""
    codigo: str = Field(..., min_length=1, max_length=50)
    nome: str = Field(..., min_length=1, max_length=200)
    descricao: Optional[str] = None
    categoria_id: Optional[int] = None
    preco_custo: Decimal = Field(..., ge=0)
    preco_venda: Decimal = Field(..., ge=0)
    estoque_minimo: int = Field(default=0, ge=0)
    estoque_atual: int = Field(default=0, ge=0)
    sku: Optional[str] = Field(None, max_length=50)
    ativo: bool = True
    
    @field_validator('codigo')
    @classmethod
    def codigo_uppercase(cls, v):
        return v.upper()
    
    @field_validator('preco_venda')
    @classmethod
    def preco_venda_maior_custo(cls, v, info):
        if 'preco_custo' in info.data and v < info.data['preco_custo']:
            raise ValueError('Preço de venda deve ser maior que preço de custo')
        return v


class ProdutoUpdate(BaseModel):
    """Schema para atualizar produto"""
    nome: Optional[str] = None
    descricao: Optional[str] = None
    categoria_id: Optional[int] = None
    preco_custo: Optional[Decimal] = None
    preco_venda: Optional[Decimal] = None
    estoque_minimo: Optional[int] = None
    estoque_atual: Optional[int] = None
    sku: Optional[str] = None
    ativo: Optional[bool] = None


class ProdutoResponse(BaseModel):
    """Schema para resposta de produto"""
    id: int
    codigo: str
    nome: str
    descricao: Optional[str]
    categoria_id: Optional[int]
    preco_custo: Decimal
    preco_venda: Decimal
    estoque_minimo: int
    estoque_atual: int
    sku: Optional[str]
    ativo: bool
    margem_lucro: float
    data_cadastro: datetime
    data_atualizacao: datetime
    
    class Config:
        from_attributes = True


class ProdutoEstoqueResponse(BaseModel):
    """Schema para resposta de estoque"""
    id: int
    codigo: str
    nome: str
    estoque_atual: int
    estoque_minimo: int
    precisa_reposicao: bool
```

---

## PASSO 4️⃣: Criar Service CRUD

### Arquivo: `packages/alfa_erp_flask/src/alfa_erp_flask/services/produtos_service.py`

```python
from decimal import Decimal
from typing import List, Optional
from alfa_erp_flask.database import db
from alfa_erp_flask.models.produtos import Produto
from alfa_erp_flask.exceptions import ClienteError


class ProdutoService:
    """Service para gerenciamento de Produtos"""
    
    @staticmethod
    def criar(codigo: str, nome: str, preco_venda: Decimal, **kwargs) -> Produto:
        """Criar novo produto"""
        
        # Validar código único
        existing = Produto.query.filter_by(codigo=codigo.upper()).first()
        if existing and not existing.deletado:
            raise ClienteError(f"Produto com código {codigo} já existe")
        
        produto = Produto(
            codigo=codigo.upper(),
            nome=nome,
            preco_venda=preco_venda,
            **kwargs
        )
        
        db.session.add(produto)
        db.session.commit()
        
        return produto
    
    @staticmethod
    def obter_por_id(produto_id: int) -> Produto:
        """Obter produto por ID"""
        produto = Produto.query.filter_by(id=produto_id, deletado=False).first()
        if not produto:
            raise ClienteError("Produto não encontrado")
        return produto
    
    @staticmethod
    def listar(skip: int = 0, limit: int = 10) -> tuple:
        """Listar produtos com paginação"""
        query = Produto.query.filter_by(deletado=False)
        total = query.count()
        produtos = query.offset(skip).limit(limit).all()
        return produtos, total
    
    @staticmethod
    def atualizar(produto_id: int, **kwargs) -> Produto:
        """Atualizar produto"""
        produto = ProdutoService.obter_por_id(produto_id)
        
        for key, value in kwargs.items():
            if value is not None and hasattr(produto, key):
                setattr(produto, key, value)
        
        db.session.commit()
        return produto
    
    @staticmethod
    def deletar(produto_id: int) -> None:
        """Deletar (soft delete) produto"""
        produto = ProdutoService.obter_por_id(produto_id)
        produto.deletado = True
        db.session.commit()
    
    @staticmethod
    def obter_estoque(produto_id: int) -> dict:
        """Obter informações de estoque"""
        produto = ProdutoService.obter_por_id(produto_id)
        
        return {
            'id': produto.id,
            'codigo': produto.codigo,
            'nome': produto.nome,
            'estoque_atual': produto.estoque_atual,
            'estoque_minimo': produto.estoque_minimo,
            'precisa_reposicao': produto.estoque_atual < produto.estoque_minimo,
            'diferenca': produto.estoque_minimo - produto.estoque_atual
        }
    
    @staticmethod
    def buscar_por_codigo(codigo: str) -> Produto:
        """Buscar produto por código"""
        produto = Produto.query.filter_by(codigo=codigo.upper(), deletado=False).first()
        if not produto:
            raise ClienteError(f"Produto {codigo} não encontrado")
        return produto
```

---

## PASSO 5️⃣: Criar Rotas (Flask)

### Arquivo: `packages/alfa_erp_flask/src/alfa_erp_flask/routes/produtos.py`

```python
from flask import Blueprint, request, jsonify
from typing import Optional
from alfa_erp_flask.services.produtos_service import ProdutoService
from alfa_erp_flask.schemas.produtos import ProdutoCreate, ProdutoUpdate, ProdutoResponse
from alfa_erp_flask.exceptions import ClienteError

produtos_bp = Blueprint('produtos', __name__, url_prefix='/api/v1/produtos')


@produtos_bp.route('', methods=['POST'])
def criar_produto():
    """Criar novo produto"""
    try:
        data = request.get_json()
        schema = ProdutoCreate(**data)
        
        produto = ProdutoService.criar(**schema.dict())
        
        return jsonify(ProdutoResponse.model_validate(produto.to_dict()).model_dump()), 201
    except Exception as e:
        return jsonify({'erro': str(e)}), 400


@produtos_bp.route('', methods=['GET'])
def listar_produtos():
    """Listar produtos com paginação"""
    skip = request.args.get('skip', 0, type=int)
    limit = request.args.get('limit', 10, type=int)
    
    try:
        produtos, total = ProdutoService.listar(skip, limit)
        
        return jsonify({
            'total': total,
            'skip': skip,
            'limit': limit,
            'produtos': [ProdutoResponse.model_validate(p.to_dict()).model_dump() for p in produtos]
        }), 200
    except Exception as e:
        return jsonify({'erro': str(e)}), 400


@produtos_bp.route('/<int:produto_id>', methods=['GET'])
def obter_produto(produto_id: int):
    """Obter produto específico"""
    try:
        produto = ProdutoService.obter_por_id(produto_id)
        return jsonify(ProdutoResponse.model_validate(produto.to_dict()).model_dump()), 200
    except ClienteError as e:
        return jsonify({'erro': str(e)}), 404
    except Exception as e:
        return jsonify({'erro': str(e)}), 400


@produtos_bp.route('/<int:produto_id>', methods=['PUT'])
def atualizar_produto(produto_id: int):
    """Atualizar produto"""
    try:
        data = request.get_json()
        schema = ProdutoUpdate(**data)
        
        produto = ProdutoService.atualizar(produto_id, **schema.dict(exclude_unset=True))
        
        return jsonify(ProdutoResponse.model_validate(produto.to_dict()).model_dump()), 200
    except ClienteError as e:
        return jsonify({'erro': str(e)}), 404
    except Exception as e:
        return jsonify({'erro': str(e)}), 400


@produtos_bp.route('/<int:produto_id>', methods=['DELETE'])
def deletar_produto(produto_id: int):
    """Deletar (soft delete) produto"""
    try:
        ProdutoService.deletar(produto_id)
        return '', 204
    except ClienteError as e:
        return jsonify({'erro': str(e)}), 404
    except Exception as e:
        return jsonify({'erro': str(e)}), 400


@produtos_bp.route('/<int:produto_id>/estoque', methods=['GET'])
def obter_estoque_produto(produto_id: int):
    """Obter informações de estoque"""
    try:
        estoque = ProdutoService.obter_estoque(produto_id)
        return jsonify(estoque), 200
    except ClienteError as e:
        return jsonify({'erro': str(e)}), 404
    except Exception as e:
        return jsonify({'erro': str(e)}), 400
```

---

## PASSO 6️⃣: Registrar Rotas em `app.py`

### Arquivo: `packages/alfa_erp_flask/src/alfa_erp_flask/app.py`

```python
# Adicionar ao create_app():

from alfa_erp_flask.routes import produtos

def create_app(config_class=None):
    app = Flask(__name__)
    
    # ... código existente ...
    
    # Registrar blueprints
    app.register_blueprint(clientes_bp)
    app.register_blueprint(produtos_bp)  # ← ADICIONAR ISSO
    
    return app
```

---

## PASSO 7️⃣: Atualizar `__init__.py` dos módulos

### Arquivo: `packages/alfa_erp_flask/src/alfa_erp_flask/models/__init__.py`

```python
from alfa_erp_flask.models.clientes import Cliente
from alfa_erp_flask.models.produtos import Produto  # ← ADICIONAR

__all__ = ['Cliente', 'Produto']
```

### Arquivo: `packages/alfa_erp_flask/src/alfa_erp_flask/schemas/__init__.py`

```python
from alfa_erp_flask.schemas.clientes import (
    ClienteCreate, ClienteUpdate, ClienteResponse
)
from alfa_erp_flask.schemas.produtos import (  # ← ADICIONAR
    ProdutoCreate, ProdutoUpdate, ProdutoResponse
)

__all__ = [
    'ClienteCreate', 'ClienteUpdate', 'ClienteResponse',
    'ProdutoCreate', 'ProdutoUpdate', 'ProdutoResponse'
]
```

### Arquivo: `packages/alfa_erp_flask/src/alfa_erp_flask/services/__init__.py`

```python
from alfa_erp_flask.services.clientes_service import ClienteService
from alfa_erp_flask.services.produtos_service import ProdutoService  # ← ADICIONAR

__all__ = ['ClienteService', 'ProdutoService']
```

### Arquivo: `packages/alfa_erp_flask/src/alfa_erp_flask/routes/__init__.py`

```python
from alfa_erp_flask.routes import clientes, produtos  # ← ADICIONAR produtos

__all__ = ['clientes', 'produtos']
```

---

## PASSO 8️⃣: Repetir para FastAPI

Faça exatamente o mesmo para FastAPI, mas com ajustes:

- **models/produtos.py** → Idêntico (SQLAlchemy é compartilhado)
- **schemas/produtos.py** → Idêntico (Pydantic é compartilhado)
- **services/produtos_service.py** → Idêntico (sem dependências do framework)
- **routes/produtos.py** → Use `APIRouter` em vez de `Blueprint` e faça endpoints `async`

### Exemplo FastAPI route:

```python
from fastapi import APIRouter, HTTPException
from typing import List

router = APIRouter(prefix='/api/v1/produtos', tags=['produtos'])


@router.post('', status_code=201)
async def criar_produto(produto: ProdutoCreate):
    """Criar novo produto"""
    try:
        produto = ProdutoService.criar(**produto.dict())
        return ProdutoResponse.model_validate(produto.to_dict())
    except ClienteError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get('')
async def listar_produtos(skip: int = 0, limit: int = 10):
    """Listar produtos"""
    produtos, total = ProdutoService.listar(skip, limit)
    return {
        'total': total,
        'produtos': [ProdutoResponse.model_validate(p.to_dict()) for p in produtos]
    }

# ... outros endpoints ...
```

---

## PASSO 9️⃣: Criar Testes

### Arquivo: `packages/alfa_erp_flask/tests/test_produtos_api.py`

```python
import pytest
from flask.testing import FlaskClient
from alfa_erp_flask.app import create_app
from alfa_erp_flask.database import db


@pytest.fixture
def client():
    """Criar cliente de teste"""
    app = create_app('TestingConfig')
    
    with app.app_context():
        db.create_all()
        yield app.test_client()
        db.session.remove()
        db.drop_all()


def test_criar_produto(client: FlaskClient):
    """Teste: criar produto"""
    response = client.post('/api/v1/produtos', json={
        'codigo': 'PROD001',
        'nome': 'Produto Teste',
        'preco_custo': 10.00,
        'preco_venda': 20.00
    })
    
    assert response.status_code == 201
    data = response.get_json()
    assert data['codigo'] == 'PROD001'


def test_listar_produtos(client: FlaskClient):
    """Teste: listar produtos"""
    response = client.get('/api/v1/produtos')
    
    assert response.status_code == 200
    data = response.get_json()
    assert 'produtos' in data
    assert 'total' in data


# ... mais testes ...
```

---

## 🔟 PASSO 10: Criar SQL (se usar MySQL)

### Arquivo: `docker-mysql/init-scripts/02-create-produtos-table.sql`

```sql
-- Tabela Produtos
CREATE TABLE produtos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    codigo VARCHAR(50) NOT NULL UNIQUE,
    nome VARCHAR(200) NOT NULL,
    descricao TEXT,
    categoria_id INT,
    preco_custo DECIMAL(10,2) NOT NULL DEFAULT 0.00,
    preco_venda DECIMAL(10,2) NOT NULL DEFAULT 0.00,
    estoque_minimo INT DEFAULT 0,
    estoque_atual INT DEFAULT 0,
    sku VARCHAR(50) UNIQUE,
    ativo BOOLEAN DEFAULT TRUE,
    data_cadastro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    data_atualizacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    deletado BOOLEAN DEFAULT FALSE,
    
    INDEX idx_codigo (codigo),
    INDEX idx_ativo (ativo),
    INDEX idx_categoria (categoria_id),
    INDEX idx_deletado (deletado)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Dados de teste
INSERT INTO produtos (codigo, nome, preco_custo, preco_venda) VALUES
('PROD001', 'Notebook', 2000.00, 3000.00),
('PROD002', 'Mouse', 50.00, 100.00);
```

---

## ✅ Checklist Completo

- [ ] Model criado (models/produtos.py)
- [ ] Schema Pydantic criado (schemas/produtos.py)
- [ ] Service CRUD criado (services/produtos_service.py)
- [ ] Routes criadas (routes/produtos.py)
- [ ] Blueprints/Routers registrados
- [ ] __init__.py atualizado
- [ ] Testes criados
- [ ] SQL criado (se MySQL)
- [ ] Testado em Flask
- [ ] Testado em FastAPI
- [ ] Ambos com mesmos endpoints

---

## 🧪 Testar Novo Módulo

### Flask

```bash
. .venv-flask-3.12\Scripts\Activate.ps1
cd packages\alfa_erp_flask
pytest tests/test_produtos_api.py -v
flask run
# Testar em http://localhost:5000/api/v1/produtos
```

### FastAPI

```bash
. .venv-fastapi-3.12-opt\Scripts\Activate.ps1
cd packages\alfa_erp_fastapi_3p12_opt
pytest tests/test_produtos_api.py -v
uvicorn alfa_erp_fastapi_opt.main:app --reload
# Testar em http://localhost:8000/docs
```

---

## 🎯 Padrão Estabelecido

Todos os novos módulos devem seguir:

```
📦 Novo Módulo (Ex: Produtos)
├── 📄 models/produtos.py      (ORM, mesmo em ambos)
├── 📄 schemas/produtos.py     (Pydantic, mesmo em ambos)
├── 📄 services/produtos_service.py (CRUD, mesmo em ambos)
├── 📄 routes/produtos.py      (Flask/FastAPI, diferentes)
└── 📄 tests/test_produtos_api.py (testes, ambos)
```

**95% de reutilização entre Flask e FastAPI!**

---

## 🔗 Próximas Leituras

- [11-FLASK_ARQUITETURA_PADRAO.md](11-FLASK_ARQUITETURA_PADRAO.md)
- [13-FASTAPI_ARQUITETURA_PADRAO.md](13-FASTAPI_ARQUITETURA_PADRAO.md)
- [19-API_ENDPOINTS_COMPLETA.md](19-API_ENDPOINTS_COMPLETA.md)

---

**Data:** 10 de janeiro de 2026  
**Padrão:** 4-Camadas (Models → Schemas → Services → Routes)  
**Reutilização:** 95% entre Flask e FastAPI  
**Status:** ✅ Pronto para expandir
