# Desenvolvimento FastAPI — Cronologia e padrões

**Versão:** 1.0
**Data:** 9 de janeiro de 2026
**Frameworks:** FastAPI 0.128.0 + SQLAlchemy 2.0.45 (puro)
**Python:** 3.12.11 (otimizado)
**JSON Parser:** orjson 3.9.12

---

## 1. Decisões e cronologia

### Fase 1: Estrutura e configuração
- **Data:** 9 jan 2026
- **Decisão:** FastAPI app factory + Pydantic Settings
- **Arquivo:** `src/alfa_erp_fastapi_opt/main.py` + `config.py`
- **Motivo:** Configuração centralizada, CORS middleware automático, ORJSONResponse para performance

### Fase 2: Database (SQLAlchemy puro)
- **Data:** 9 jan 2026
- **Decisão:** SQLAlchemy 2.0 sem Flask-SQLAlchemy (mais leve)
- **Arquivo:** `src/alfa_erp_fastapi_opt/database.py`
- **Motivo:** Menos dependências, controle total, Dependency Injection nativo do FastAPI

### Fase 3: Modelos com type hints
- **Data:** 9 jan 2026
- **Decisão:** SQLAlchemy 2.0 com `Mapped` e type hints nativos
- **Arquivo:** `src/alfa_erp_fastapi_opt/models/clientes.py`
- **Motivo:** Type safety automática, melhor IDE support, validação em tempo de compilação

### Fase 4: APIRouter e endpoints assincronizados
- **Data:** 9 jan 2026
- **Decisão:** APIRouter com `async def` e Dependency Injection
- **Arquivo:** `src/alfa_erp_fastapi_opt/routes/clientes.py`
- **Motivo:** Async nativo, melhor throughput, documentação OpenAPI automática

### Fase 5: Serviços de negócio
- **Data:** 9 jan 2026
- **Decisão:** Classe estática `ClienteService` idêntica ao Flask
- **Arquivo:** `src/alfa_erp_fastapi_opt/services/clientes_service.py`
- **Motivo:** Compatibilidade com Flask, reutilização de código, testes isolados

### Fase 6: JSON Parser otimizado
- **Data:** 9 jan 2026
- **Decisão:** orjson como default via `ORJSONResponse`
- **Arquivo:** `src/alfa_erp_fastapi_opt/main.py`
- **Motivo:** +30% performance em serialização JSON, nativo em Rust

### Fase 7: Testes assincronizados
- **Data:** 9 jan 2026
- **Decisão:** pytest + pytest-asyncio + TestClient
- **Arquivo:** `tests/test_clientes_api.py`
- **Motivo:** Testes completos de endpoints async, fixtures compartilhadas

---

## 2. Padrões adotados

### Padrão: FastAPI app direto
```python
# main.py
from fastapi import FastAPI
from fastapi.responses import ORJSONResponse

app = FastAPI(
    title="Alfa ERP Backend",
    version="0.1.0a1",
    debug=settings.debug,
    default_response_class=ORJSONResponse,  # JSON otimizado
)

# Middleware + rotas
app.add_middleware(CORSMiddleware, ...)
app.include_router(clientes_router, prefix="/api/v1")
```

**Benefícios:**
- ✓ Aplicação direta (sem factory, mais rápida)
- ✓ ORJSONResponse automático em todas as respostas
- ✓ CORS configurado centralmente

### Padrão: APIRouter por módulo
```python
# routes/clientes.py
router = APIRouter(prefix="/clientes", tags=["Clientes"])

@router.post("", response_model=ClienteResponse, status_code=201)
async def criar_cliente(cliente_data: ClienteCreate, db: Session = Depends(get_db)):
    return ClienteService.criar_cliente(db, cliente_data)

# main.py
app.include_router(clientes_router, prefix="/api/v1")
```

**Benefícios:**
- ✓ Escalabilidade: adicione routers sem modificar app
- ✓ Validação automática de entrada/saída
- ✓ Documentação OpenAPI automática por router

### Padrão: Dependency Injection
```python
# database.py
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# routes/clientes.py
@router.post("")
async def criar_cliente(cliente_data: ClienteCreate, db: Session = Depends(get_db)):
    # db é injetado automaticamente
    return ClienteService.criar_cliente(db, cliente_data)
```

**Benefícios:**
- ✓ Testável: fácil substituir `get_db` em testes
- ✓ Automático: FastAPI gerencia ciclo de vida
- ✓ Limpo: sem global state

### Padrão: Resposta com type hints
```python
@router.get("/{cliente_id}", response_model=ClienteResponse)
async def obter_cliente(cliente_id: int, db: Session = Depends(get_db)):
    return ClienteService.obter_cliente(db, cliente_id)
```

**Benefícios:**
- ✓ Validação de resposta automática
- ✓ Documentação OpenAPI precisa
- ✓ Type checking em IDE

### Padrão: Exception handling automático
```python
@router.post("")
async def criar_cliente(cliente_data: ClienteCreate, db: Session = Depends(get_db)):
    try:
        return ClienteService.criar_cliente(db, cliente_data)
    except ClienteJaExisteError as e:
        raise HTTPException(status_code=400, detail=str(e))
```

**Benefícios:**
- ✓ HTTPException automaticamente retorna JSON com status
- ✓ Documentação automática de possíveis erros
- ✓ Tratamento consistente

### Padrão: Async nativo
```python
@router.get("")
async def listar_clientes(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db),
):
    # Suporta await para I/O bound operations
    return ClienteService.listar_clientes(db, skip, limit)
```

**Benefícios:**
- ✓ High throughput via async (suporta 10k+ requisições)
- ✓ Não bloqueia threads em I/O
- ✓ Melhor uso de CPU em máquinas multi-core

---

## 3. Estrutura de diretórios e arquivo

```
packages/alfa_erp_fastapi_3p12_opt/
├── src/alfa_erp_fastapi_opt/
│   ├── __init__.py                # Pacote Python
│   ├── __about__.py               # Versão e metadados
│   ├── main.py                    # app FastAPI + setup
│   ├── config.py                  # Settings (Pydantic)
│   ├── database.py                # SQLAlchemy engine, SessionLocal, get_db()
│   ├── exceptions.py              # ClienteError, ClienteJaExisteError, ...
│   ├── models/
│   │   ├── __init__.py
│   │   ├── clientes.py            # class Cliente(Base) com Mapped
│   │   └── ...
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── clientes.py            # ClienteCreate, ClienteUpdate, ClienteResponse
│   │   └── ...
│   ├── services/
│   │   ├── __init__.py
│   │   ├── clientes_service.py    # class ClienteService (métodos estáticos)
│   │   └── ...
│   └── routes/
│       ├── __init__.py
│       ├── clientes.py            # router (APIRouter)
│       └── ...
├── tests/
│   ├── __init__.py
│   ├── test_clientes_api.py       # Testes com TestClient + async
│   ├── conftest.py (opcional)     # Fixtures compartilhadas
│   └── ...
├── pyproject.toml                 # Dependencies + build config
├── README.md                       # Quick start
└── .env (gitignored)              # Variáveis de ambiente
```

---

## 4. Como adicionar um novo módulo (passo a passo)

### Exemplo: módulo "Vendas"

#### Passo 1: Criar model com type hints
```python
# src/alfa_erp_fastapi_opt/models/vendas.py
from sqlalchemy.orm import Mapped, mapped_column

class Venda(Base):
    __tablename__ = "vendas"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    numero: Mapped[str] = mapped_column(String(20), unique=True, nullable=False, index=True)
    cliente_id: Mapped[int] = mapped_column(Integer, ForeignKey("clientes.id"), nullable=False)
    data: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, index=True)
    total: Mapped[float] = mapped_column(Float, nullable=False)
    # ... mais campos com Mapped ...
```

#### Passo 2: Criar schemas (idêntico ao Flask)
```python
# src/alfa_erp_fastapi_opt/schemas/vendas.py
class VendaCreate(BaseModel):
    numero: str
    cliente_id: int
    total: float

class VendaResponse(VendaCreate):
    id: int
    data: datetime

    class Config:
        from_attributes = True
```

#### Passo 3: Criar service (idêntico ao Flask)
```python
# src/alfa_erp_fastapi_opt/services/vendas_service.py
class VendaService:
    @staticmethod
    def criar_venda(db: Session, venda_data: VendaCreate) -> Venda:
        nova_venda = Venda(**venda_data.model_dump())
        db.add(nova_venda)
        db.commit()
        db.refresh(nova_venda)
        return nova_venda
    
    # ... listar, obter, atualizar, deletar ...
```

#### Passo 4: Criar routes com async
```python
# src/alfa_erp_fastapi_opt/routes/vendas.py
router = APIRouter(prefix="/vendas", tags=["Vendas"])

@router.post("", response_model=VendaResponse, status_code=201)
async def criar_venda(venda_data: VendaCreate, db: Session = Depends(get_db)):
    try:
        return VendaService.criar_venda(db, venda_data)
    except IntegrityError as e:
        raise HTTPException(status_code=400, detail="Venda duplicada")

# ... GET, PUT, DELETE com async ...
```

#### Passo 5: Registrar no app
```python
# main.py
from alfa_erp_fastapi_opt.routes.vendas import router as vendas_router

app.include_router(vendas_router, prefix="/api/v1")
```

#### Passo 6: Adicionar testes
```python
# tests/test_vendas_api.py
@pytest.mark.asyncio
async def test_criar_venda(client, venda_valida):
    response = client.post("/api/v1/vendas", json=venda_valida)
    assert response.status_code == 201
    # ...
```

---

## 5. Configurações (Pydantic Settings)

### Development
```python
# config.py
class Settings(BaseSettings):
    debug: bool = True
    database_url: str = "sqlite:///./alfa_erp_fastapi_opt.db"
    cors_origins: list[str] = ["http://localhost:3000", "http://localhost:8000"]
```

**Uso:**
```bash
export DEBUG=true
uvicorn alfa_erp_fastapi_opt.main:app --reload
```

### Testing
```python
# conftest.py - sobrescrever settings
@pytest.fixture
def app_override():
    settings.database_url = "sqlite:///:memory:"
    return app
```

### Production
```python
# .env
DEBUG=false
DATABASE_URL=postgresql://user:pass@host/db
CORS_ORIGINS=["https://api.example.com", "https://app.example.com"]
```

---

## 6. Comandos úteis

```bash
# Instalar
cd packages/alfa_erp_fastapi_3p12_opt
. ..\..\.venv-fastapi-3.12-opt\Scripts\Activate.ps1
uv pip install -e .
uv pip install -e ".[dev]"

# Rodar servidor (desenvolvimento)
uvicorn alfa_erp_fastapi_opt.main:app --reload --host 0.0.0.0 --port 8000
# Docs: http://localhost:8000/docs
# ReDoc: http://localhost:8000/redoc

# Rodar testes
pytest
pytest -v
pytest --cov=alfa_erp_fastapi_opt

# Verificar tipos
mypy src/alfa_erp_fastapi_opt --ignore-missing-imports

# Formatar
black src/ tests/
isort src/ tests/

# Lint
ruff check src/ tests/
ruff check src/ tests/ --fix
```

---

## 7. Dependências principais

| Pacote | Versão | Função |
|--------|--------|--------|
| FastAPI | >=0.109.0 | Framework web ASGI |
| uvicorn[standard] | >=0.27.0 | Servidor ASGI |
| SQLAlchemy | >=2.0.45 | ORM puro |
| Pydantic | >=2.6.4 | Validação |
| pydantic-settings | >=2.2.1 | Config management |
| email-validator | >=2.1.0 | Validação email |
| orjson | >=3.9.12 | JSON parser otimizado (+30%) |
| pytest | >=7.4.4 | Testes (dev) |
| pytest-asyncio | >=0.23.2 | Testes async (dev) |
| ruff | >=0.2.2 | Lint (dev) |
| black | >=24.1.1 | Formatação (dev) |

---

## 8. Performance e otimizações

### ORJSONResponse
```python
# Todos os endpoints automaticamente retornam JSON via orjson
app = FastAPI(default_response_class=ORJSONResponse)
```

**Benefício:** +30% mais rápido em serialização vs json padrão

### Async/Await
```python
@router.get("")
async def listar_clientes(db: Session = Depends(get_db)):
    # Não bloqueia thread enquanto aguarda DB
    return ClienteService.listar_clientes(db, skip, limit)
```

**Benefício:** Suporta 10k+ requisições simultâneas com poucos workers

### Type hints e validação automática
```python
@router.post("")
async def criar_cliente(cliente_data: ClienteCreate):
    # Pydantic valida entrada automaticamente
    # Response validada automaticamente
    ...
```

**Benefício:** Menos código, mais seguro

---

## 9. Notas e limitações

### ✓ Vantagens FastAPI
- Async nativo (melhor throughput)
- Documentação automática (OpenAPI/Swagger UI)
- Validação automática entrada/saída
- Type hints integradas
- Performance superior (orjson, async)
- Moderno e bem mantido

### ✗ Limitações FastAPI
- Comunidade menor que Flask
- Curva de aprendizado (async/await)
- Menos ferramentas terceirizadas
- Sem integração com ERP original (Flask)

---

## 10. Checklist de desenvolvimento de novo módulo

- [ ] Criar `models/<modulo>.py` com Mapped
- [ ] Criar `schemas/<modulo>.py`
- [ ] Criar `services/<modulo>_service.py`
- [ ] Criar `routes/<modulo>.py` com APIRouter async
- [ ] Registrar router em `main.py`
- [ ] Criar `tests/test_<modulo>_api.py` com async
- [ ] Executar `pytest` (pass 100%)
- [ ] Verificar coverage
- [ ] Testar docs em `/docs`
- [ ] Documentar em README

---

## 11. Documentação automática

FastAPI gera documentação OpenAPI automaticamente:

```
GET  http://localhost:8000/docs          # Swagger UI (interativo)
GET  http://localhost:8000/redoc         # ReDoc (limpo)
GET  http://localhost:8000/openapi.json  # JSON OpenAPI 3.0
```

**Exemplo em Swagger:**
1. Acesse `http://localhost:8000/docs`
2. Veja todos os endpoints listados
3. Teste endpoints diretamente na UI
4. Veja schemas, tipos, validações

---

**Última atualização:** 9 de janeiro de 2026
**Próxima revisão:** Após implementação de 5 módulos
