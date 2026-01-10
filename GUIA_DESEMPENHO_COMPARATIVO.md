# Guia de Desenvolvimento Comparativo: Flask vs FastAPI

**Data:** 9 de janeiro de 2026
**Objetivo:** Documentar o desenvolvimento paralelo de duas implementações (Flask e FastAPI) do backend Alfa ERP, comparando padrões, performance e manutenibilidade.

---

## Sumário executivo

| Aspecto | Flask | FastAPI |
|---------|-------|---------|
| **Python** | 3.12.11 | 3.12.11 (otimizado) |
| **Ambiente** | `.venv-flask-3.12` | `.venv-fastapi-3.12-opt` |
| **Porta padrão** | 5000 | 8000 |
| **Async** | Não nativo (WSGI) | Nativo (ASGI) |
| **Validação** | Pydantic 2.6.4 | Pydantic 2.12.5 (latest) |
| **JSON Parser** | Padrão | orjson (otimizado) |
| **Routes** | 9 (6 API + 3 sistema) | 12 (6 API + 6 sistema) |
| **Status** | ✓ Funcional | ✓ Funcional |

---

## 1. Arquitetura e estrutura

### Flask
```
packages/alfa_erp_flask/
├── src/alfa_erp_flask/
│   ├── app.py              # Factory pattern
│   ├── config.py           # Configurações (3 ambientes)
│   ├── database.py         # SQLAlchemy + Flask-SQLAlchemy
│   ├── exceptions.py       # Exceptions customizadas
│   ├── models/
│   │   ├── __init__.py
│   │   └── clientes.py     # ORM modelo
│   ├── schemas/
│   │   ├── __init__.py
│   │   └── clientes.py     # Pydantic v2 schemas
│   ├── services/
│   │   ├── __init__.py
│   │   └── clientes_service.py  # Lógica de negócio
│   └── routes/
│       ├── __init__.py
│       └── clientes.py     # Blueprint com 6 endpoints
├── tests/
│   ├── __init__.py
│   └── test_clientes_api.py # Testes com pytest
└── pyproject.toml
```

### FastAPI
```
packages/alfa_erp_fastapi_3p12_opt/
├── src/alfa_erp_fastapi_opt/
│   ├── main.py             # App FastAPI + rotas
│   ├── config.py           # Configurações (Settings)
│   ├── database.py         # SQLAlchemy (sem Flask)
│   ├── exceptions.py       # Exceptions customizadas
│   ├── models/
│   │   ├── __init__.py
│   │   └── clientes.py     # ORM modelo (Mapped columns)
│   ├── schemas/
│   │   ├── __init__.py
│   │   └── clientes.py     # Pydantic v2 schemas
│   ├── services/
│   │   ├── __init__.py
│   │   └── clientes_service.py  # Lógica de negócio
│   └── routes/
│       ├── __init__.py
│       └── clientes.py     # APIRouter com 6 endpoints
├── tests/
│   ├── __init__.py
│   └── test_clientes_api.py # Testes com pytest + async
└── pyproject.toml
```

**Similitude:** Ambos usam padrão modular idêntico (models/schemas/services/routes).

**Diferença:** FastAPI não precisa de Flask-SQLAlchemy; usa SQLAlchemy puro + Pydantic.

---

## 2. Framework e dependências

### Flask (3.12.11)
```
Flask==3.0.3              # Framework web (WSGI)
Flask-SQLAlchemy==3.1.1   # Integração com SQLAlchemy
Flask-CORS==4.0.0         # CORS middleware
SQLAlchemy==2.0.45        # ORM
Pydantic==2.6.4           # Validação
```

**Características:**
- WSGI (sincrónico)
- Blueprints para organização
- Database via `flask-sqlalchemy`
- Session gerenciada automaticamente
- Suporte a Pydantic como validação

### FastAPI (3.12.11 - Otimizado)
```
fastapi>=0.109.0          # Framework web (ASGI)
uvicorn[standard]>=0.27.0 # Server ASGI
SQLAlchemy>=2.0.45        # ORM puro
Pydantic>=2.12.5          # Validação (latest)
pydantic-settings>=2.2.1  # Config management
email-validator>=2.1.0    # Validação email
orjson>=3.9.12            # JSON parser otimizado
```

**Características:**
- ASGI (assincrónico)
- APIRouter para organização
- SQLAlchemy direto (sem wrapper)
- Async nativo
- orjson para +30% performance em JSON
- Pydantic mais recente

**Vantagem FastAPI:** Versões mais recentes = mais otimizações.

---

## 3. Definição de modelos (ORM)

### Flask
```python
from alfa_erp_flask.database import db

class Cliente(db.Model):
    __tablename__ = "clientes"
    
    id = db.Column(db.Integer, primary_key=True, index=True)
    codigo = db.Column(db.String(20), unique=True, nullable=False, index=True)
    # ... campos ...
    
    def to_dict(self):
        return {
            "id": self.id,
            "codigo": self.codigo,
            # ... mapping manual ...
        }
```

**Características:**
- Herança de `db.Model`
- `db.Column()` para definir campos
- Indexação direta
- Método manual `to_dict()` para serialização

### FastAPI
```python
from sqlalchemy.orm import Mapped, mapped_column

class Cliente(Base):
    __tablename__ = "clientes"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    codigo: Mapped[str] = mapped_column(String(20), unique=True, nullable=False, index=True)
    # ... campos com type hints ...
    
    __table_args__ = (
        Index("ix_clientes_criado_em", "criado_em"),
    )
```

**Características:**
- Herança de `Base` (declarative_base)
- Type hints nativos (`Mapped[str]`)
- `mapped_column()` para definir campos
- Type safety automática
- Indexes em `__table_args__`

**Vantagem FastAPI:** Type hints integrados = melhor IDE support e type checking.

---

## 4. Schemas (Pydantic)

### Flask
```python
class ClienteBase(BaseModel):
    codigo: str = Field(..., min_length=1, max_length=20)
    # ... campos ...

class ClienteResponse(ClienteBase):
    id: int
    criado_em: datetime
    
    class Config:
        from_attributes = True
```

### FastAPI
```python
class ClienteBase(BaseModel):
    codigo: str = Field(..., min_length=1, max_length=20)
    # ... campos ...

class ClienteResponse(ClienteBase):
    id: int
    criado_em: datetime
    
    class Config:
        from_attributes = True
```

**Similitude completa:** Ambos usam Pydantic 2.x idêntico.

---

## 5. Lógica de negócio (Services)

### Flask
```python
@staticmethod
def criar_cliente(cliente_data: ClienteCreate) -> Cliente:
    try:
        novo_cliente = Cliente(**cliente_data.model_dump())
        db.session.add(novo_cliente)
        db.session.commit()
        return novo_cliente
    except IntegrityError as e:
        db.session.rollback()
        raise ClienteJaExisteError(...) from e
```

**Características:**
- Session gerenciada via `db.session`
- Commit/rollback manual
- Síncrono

### FastAPI
```python
@staticmethod
def criar_cliente(db: Session, cliente_data: ClienteCreate) -> Cliente:
    try:
        novo_cliente = Cliente(**cliente_data.model_dump())
        db.add(novo_cliente)
        db.commit()
        db.refresh(novo_cliente)
        return novo_cliente
    except IntegrityError as e:
        db.rollback()
        raise ClienteJaExisteError(...) from e
```

**Características:**
- Session injetada como parâmetro (dependency injection)
- Commit/rollback manual
- `db.refresh()` para refetch
- Síncrono (pode ser async)

**Similitude:** Mesma lógica, diferença em como a session é obtida.

---

## 6. Rotas (endpoints)

### Flask
```python
@clientes_bp.route("", methods=["POST"])
def criar_cliente():
    data = request.get_json()
    cliente_data = ClienteCreate(**data)
    cliente = ClienteService.criar_cliente(cliente_data)
    return jsonify(ClienteResponse.model_validate(cliente).model_dump()), 201
```

**Características:**
- Decorator `@clientes_bp.route()`
- `request.get_json()` para ler body
- Retorna tupla `(response, status_code)`
- Função síncrona

### FastAPI
```python
@router.post("", response_model=ClienteResponse, status_code=201)
async def criar_cliente(cliente_data: ClienteCreate, db: Session = Depends(get_db)):
    try:
        return ClienteService.criar_cliente(db, cliente_data)
    except ClienteJaExisteError as e:
        raise HTTPException(status_code=400, detail=str(e))
```

**Características:**
- Decorator `@router.post()` com type hints
- Validação automática de Pydantic
- Dependency injection (`Depends(get_db)`)
- Async nativo
- Documentação automática (OpenAPI)

**Vantagem FastAPI:**
- Validação automática
- Async support
- Documentação interativa (Swagger UI)
- Menos boilerplate

---

## 7. Testes

### Flask
```python
def test_criar_cliente(client, cliente_valido):
    response = client.post("/api/v1/clientes", json=cliente_valido)
    assert response.status_code == 201
    data = json.loads(response.data)
    assert data["nome"] == cliente_valido["nome"]
```

**Características:**
- `client` é `app.test_client()`
- Síncrono
- Response em `response.data` (bytes)

### FastAPI
```python
@pytest.mark.asyncio
async def test_criar_cliente(client, cliente_valido):
    response = client.post("/api/v1/clientes", json=cliente_valido)
    assert response.status_code == 201
    data = response.json()
    assert data["nome"] == cliente_valido["nome"]
```

**Características:**
- `client` é `TestClient(app)`
- Suporta async
- Response em `response.json()`
- Mais direto

**Similitude:** Ambos usam `pytest` com fixtures.

---

## 8. Instalação e execução

### Flask
```bash
cd packages/alfa_erp_flask
. ..\..\.venv-flask-3.12\Scripts\Activate.ps1
uv pip install -e .
uv pip install -e ".[dev]"

# Rodar servidor
flask run --reload
# http://localhost:5000
```

### FastAPI
```bash
cd packages/alfa_erp_fastapi_3p12_opt
. ..\..\.venv-fastapi-3.12-opt\Scripts\Activate.ps1
uv pip install -e .
uv pip install -e ".[dev]"

# Rodar servidor
uvicorn alfa_erp_fastapi_opt.main:app --reload --host 0.0.0.0 --port 8000
# http://localhost:8000
# Docs: http://localhost:8000/docs (Swagger UI)
```

---

## 9. Recursos e documentação

### Flask
- **Status codes:** Manual via tuplas
- **Documentação:** Não integrada (Flask-RESTX opcional)
- **Docs automáticos:** Não

### FastAPI
- **Status codes:** Declarativo via `status_code=`
- **Documentação:** OpenAPI automático
- **Docs automáticos:** Swagger UI (`/docs`) + ReDoc (`/redoc`)

**Vantagem FastAPI:** Documentação automática e interativa.

---

## 10. Decisões de design

| Decisão | Flask | FastAPI | Justificativa |
|---------|-------|---------|---------------|
| **Estrutura de projeto** | Idêntica | Idêntica | Facilita migração |
| **Models ORM** | SQLAlchemy 2.0 | SQLAlchemy 2.0 | Compatibilidade |
| **Validação** | Pydantic 2.6.4 | Pydantic 2.12.5 (latest) | Otimizações FastAPI |
| **Database access** | Flask-SQLAlchemy | SQLAlchemy puro | Menos dependências FastAPI |
| **Async** | Não | Sim | Performance FastAPI |
| **JSON parser** | Padrão | orjson | +30% performance |
| **API prefix** | Manual em routes | config.py | Centralizado FastAPI |

---

## 11. Pontos de referência

### Compatibilidade de contrato API

Ambas expõem:
- `POST /api/v1/clientes` — criar cliente
- `GET /api/v1/clientes` — listar com paginação
- `GET /api/v1/clientes/{id}` — obter cliente
- `PUT /api/v1/clientes/{id}` — atualizar cliente
- `DELETE /api/v1/clientes/{id}` — deletar (soft)
- `GET /api/v1/clientes/{id}/credito` — consultar crédito

**Respostas JSON:** Idênticas entre Flask e FastAPI.

---

## 12. Próximos passos de desenvolvimento

1. **Adicionar mais módulos:** Vendas, NFe, NFS-e, Compras (replicar em ambos)
2. **Benchmarks:** Medir throughput, latência, uso de memória
3. **Cache:** Redis em ambos
4. **Autenticação:** JWT integrado
5. **Migration:** Alembic para versionamento de banco
6. **Documentação:** API specs (OpenAPI 3.0)

---

## 13. Recomendações finais

### Use Flask se:
- ✓ Compatibilidade total com ERP original (Flask) for crítica
- ✓ Equipe está mais familiarizada com Flask
- ✓ Projeto não necessita de performance extrema
- ✓ Preferir WSGI (servidores tradicionais)

### Use FastAPI se:
- ✓ Performance é crítica (AsyncIO + orjson)
- ✓ Precisa de documentação automática
- ✓ Projeto vai escalar (microserviços, high-throughput)
- ✓ Equipe está aberta a async/await
- ✓ Quer vantagens modernas (type safety, validation automática)

### Recomendação:
**FastAPI** para novos projetos + mantém Flask como fallback de compatibilidade.

---

**Autor:** Equipe Alfa ERP  
**Data:** 9 de janeiro de 2026  
**Versão:** 1.0 (Documentação inicial)
