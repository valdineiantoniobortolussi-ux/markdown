# Desenvolvimento Flask — Cronologia e padrões

**Versão:** 1.0
**Data:** 9 de janeiro de 2026
**Frameworks:** Flask 3.0.3 + SQLAlchemy 2.0.45
**Python:** 3.12.11

---

## 1. Decisões e cronologia

### Fase 1: Estrutura e configuração
- **Data:** 9 jan 2026
- **Decisão:** Usar Factory Pattern (`create_app()`) para flexibilidade de testes e ambientes
- **Arquivo:** `src/alfa_erp_flask/app.py`
- **Motivo:** Permite criar múltiplas instâncias com configurações diferentes

### Fase 2: Database e ORM
- **Data:** 9 jan 2026
- **Decisão:** Flask-SQLAlchemy para simplificar integração com Flask
- **Arquivo:** `src/alfa_erp_flask/database.py`
- **Motivo:** Gerenciamento automático de sessions, menos boilerplate

### Fase 3: Modelos e Validação
- **Data:** 9 jan 2026
- **Decisão:** Pydantic v2 + SQLAlchemy ORM
- **Arquivo:** `src/alfa_erp_flask/models/clientes.py`
- **Motivo:** Type hints automáticas, validação integrada

### Fase 4: Blueprints e Rotas
- **Data:** 9 jan 2026
- **Decisão:** Blueprint por módulo (`clientes_bp`)
- **Arquivo:** `src/alfa_erp_flask/routes/clientes.py`
- **Motivo:** Escalabilidade, cada módulo é independente

### Fase 5: Serviços de negócio
- **Data:** 9 jan 2026
- **Decisão:** Classe estática `ClienteService` com métodos organizados
- **Arquivo:** `src/alfa_erp_flask/services/clientes_service.py`
- **Motivo:** Separação de concerns, reutilização, testes isolados

### Fase 6: Testes
- **Data:** 9 jan 2026
- **Decisão:** pytest + fixtures + `app.test_client()`
- **Arquivo:** `tests/test_clientes_api.py`
- **Motivo:** Padrão de testes Flask, isolation via memory DB

---

## 2. Padrões adotados

### Padrão: Factory Pattern
```python
# app.py
def create_app(config_class=None):
    app = Flask(__name__)
    if config_class is None:
        config_class = get_config()
    app.config.from_object(config_class)
    db.init_app(app)
    # ... registrar blueprints, handlers ...
    return app

# main ou cli
app = create_app()
```

**Benefícios:**
- ✓ Fácil criar app com diferentes configs (dev/test/prod)
- ✓ Testável sem side effects globais
- ✓ Suporta múltiplas instâncias

### Padrão: Blueprints por módulo
```python
# routes/clientes.py
clientes_bp = Blueprint("clientes", __name__, url_prefix="/api/v1/clientes")

@clientes_bp.route("", methods=["POST"])
def criar_cliente():
    # ...

# app.py
app.register_blueprint(clientes_bp)
```

**Benefícios:**
- ✓ Escalabilidade: adicione novos módulos sem modificar app.py
- ✓ Isolamento: cada blueprint é independente
- ✓ Organização: todas as rotas de um módulo em um arquivo

### Padrão: Service Layer
```python
class ClienteService:
    @staticmethod
    def criar_cliente(cliente_data: ClienteCreate) -> Cliente:
        # lógica de negócio
        db.session.add(novo_cliente)
        db.session.commit()
        return novo_cliente

# routes/clientes.py
def criar_cliente():
    data = request.get_json()
    cliente_data = ClienteCreate(**data)
    cliente = ClienteService.criar_cliente(cliente_data)
    return jsonify(...), 201
```

**Benefícios:**
- ✓ Reutilização: service pode ser chamado de CLI, celery tasks, etc.
- ✓ Testabilidade: testa service isolado de HTTP
- ✓ Manutenção: lógica centralizada

### Padrão: Validação com Pydantic
```python
# schemas/clientes.py
class ClienteCreate(ClienteBase):
    pass

# routes/clientes.py
cliente_data = ClienteCreate(**request.get_json())  # Valida automaticamente
```

**Benefícios:**
- ✓ Validação declarativa
- ✓ Mensagens de erro automáticas
- ✓ Type hints integradas

### Padrão: Exception Handling
```python
# exceptions.py
class ClienteJaExisteError(ClienteError):
    pass

# services/clientes_service.py
try:
    db.session.commit()
except IntegrityError:
    raise ClienteJaExisteError(...)

# routes/clientes.py
try:
    cliente = ClienteService.criar_cliente(cliente_data)
    return jsonify(...), 201
except ClienteJaExisteError as e:
    return jsonify({"detail": str(e)}), 400
```

**Benefícios:**
- ✓ Erros específicos do domínio
- ✓ Fácil converter para HTTP responses
- ✓ Testes mais claros

---

## 3. Estrutura de diretórios e arquivo

```
packages/alfa_erp_flask/
├── src/alfa_erp_flask/
│   ├── __init__.py                # Exports principais (app)
│   ├── __about__.py               # Versão e metadados
│   ├── app.py                     # Factory: create_app()
│   ├── config.py                  # Settings (dev/test/prod)
│   ├── database.py                # db = SQLAlchemy(), init_db()
│   ├── exceptions.py              # ClienteError, ClienteJaExisteError, ...
│   ├── models/
│   │   ├── __init__.py
│   │   ├── clientes.py            # class Cliente(db.Model)
│   │   ├── vendas.py              # Placeholder para futuro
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
│       ├── clientes.py            # clientes_bp (Blueprint)
│       └── ...
├── tests/
│   ├── __init__.py
│   ├── test_clientes_api.py       # Testes via TestClient
│   ├── conftest.py (opcional)     # Fixtures compartilhadas
│   └── ...
├── pyproject.toml                 # Dependencies + build config
├── README.md                       # Quick start
└── .env (gitignored)              # Variáveis de ambiente
```

---

## 4. Como adicionar um novo módulo (passo a passo)

### Exemplo: módulo "Vendas"

#### Passo 1: Criar model
```python
# src/alfa_erp_flask/models/vendas.py
from alfa_erp_flask.database import db

class Venda(db.Model):
    __tablename__ = "vendas"
    id = db.Column(db.Integer, primary_key=True, index=True)
    numero = db.Column(db.String(20), unique=True, nullable=False, index=True)
    cliente_id = db.Column(db.Integer, db.ForeignKey("clientes.id"), nullable=False)
    data = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    total = db.Column(db.Float, nullable=False)
    # ... mais campos ...
```

#### Passo 2: Criar schemas
```python
# src/alfa_erp_flask/schemas/vendas.py
class VendaCreate(BaseModel):
    numero: str
    cliente_id: int
    total: float
    # ...

class VendaResponse(VendaCreate):
    id: int
    data: datetime
```

#### Passo 3: Criar service
```python
# src/alfa_erp_flask/services/vendas_service.py
class VendaService:
    @staticmethod
    def criar_venda(venda_data: VendaCreate) -> Venda:
        nova_venda = Venda(**venda_data.model_dump())
        db.session.add(nova_venda)
        db.session.commit()
        return nova_venda
    
    # ... listar, obter, atualizar, deletar ...
```

#### Passo 4: Criar routes (Blueprint)
```python
# src/alfa_erp_flask/routes/vendas.py
vendas_bp = Blueprint("vendas", __name__, url_prefix="/api/v1/vendas")

@vendas_bp.route("", methods=["POST"])
def criar_venda():
    data = request.get_json()
    venda_data = VendaCreate(**data)
    venda = VendaService.criar_venda(venda_data)
    return jsonify(VendaResponse.model_validate(venda).model_dump()), 201

# ... GET, PUT, DELETE ...
```

#### Passo 5: Registrar no app
```python
# app.py
from alfa_erp_flask.routes.vendas import vendas_bp

app.register_blueprint(vendas_bp)
```

#### Passo 6: Adicionar testes
```python
# tests/test_vendas_api.py
class TestVendasAPI:
    def test_criar_venda(self, client, venda_valida):
        response = client.post("/api/v1/vendas", json=venda_valida)
        assert response.status_code == 201
        # ...
```

---

## 5. Configurações (ambientes)

### Development
```python
# config.py - DevelopmentConfig
DEBUG = True
TESTING = False
SQLALCHEMY_DATABASE_URI = "sqlite:///alfa_erp_flask_dev.db"
```

**Uso:**
```bash
export FLASK_ENV=development
flask run
```

### Testing
```python
# config.py - TestingConfig
TESTING = True
SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"  # In-memory para testes rápidos
```

**Uso:**
```bash
export FLASK_ENV=testing
pytest
```

### Production
```python
# config.py - ProductionConfig
DEBUG = False
TESTING = False
SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL")  # PostgreSQL
```

**Uso:**
```bash
export FLASK_ENV=production
export DATABASE_URL=postgresql://user:pass@host/db
gunicorn -w 4 -b 0.0.0.0:5000 'alfa_erp_flask:app'
```

---

## 6. Comandos úteis

```bash
# Instalar
cd packages/alfa_erp_flask
. ..\..\.venv-flask-3.12\Scripts\Activate.ps1
uv pip install -e .
uv pip install -e ".[dev]"

# Rodar servidor (desenvolvimento)
flask run --reload
# ou
python -m flask run

# Rodar testes
pytest
pytest -v                    # Verbose
pytest --cov=alfa_erp_flask  # Com cobertura

# Verificar tipos (opcional)
mypy src/alfa_erp_flask --ignore-missing-imports

# Formatar código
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
| Flask | 3.0.3 | Framework web WSGI |
| Flask-SQLAlchemy | 3.1.1 | Integração SQLAlchemy |
| Flask-CORS | 4.0.0 | CORS middleware |
| SQLAlchemy | 2.0.45 | ORM |
| Pydantic | 2.6.4 | Validação |
| python-dotenv | 1.0.1 | Variáveis de ambiente |
| pytest | 7.4.4 | Testes (dev) |
| ruff | 0.2.2 | Lint (dev) |
| black | 24.1.1 | Formatação (dev) |

---

## 8. Notas e limitações

### ✓ Vantagens Flask
- Simplicidade e familiaridade
- Comunidade madura
- Síncrono (mais fácil de debugar)
- Compatible com ERP original

### ✗ Limitações Flask
- Sem async nativo (WSGI)
- Performance limitada em I/O
- Sem documentação automática
- Mais boilerplate em algumas áreas

---

## 9. Checklist de desenvolvimento de novo módulo

- [ ] Criar `models/<modulo>.py`
- [ ] Criar `schemas/<modulo>.py`
- [ ] Criar `services/<modulo>_service.py`
- [ ] Criar `routes/<modulo>.py` com Blueprint
- [ ] Registrar Blueprint em `app.py`
- [ ] Criar `tests/test_<modulo>_api.py`
- [ ] Executar `pytest` (pass 100%)
- [ ] Verificar coverage (`pytest --cov`)
- [ ] Documentar em README

---

**Última atualização:** 9 de janeiro de 2026
**Próxima revisão:** Após implementação de 5 módulos
