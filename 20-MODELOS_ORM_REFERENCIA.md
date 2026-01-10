# 📊 MODELOS ORM — Referência Técnica

**Data:** 10 de janeiro de 2026  
**Framework:** SQLAlchemy 2.0.45  
**Status:** ✅ Referência Completa

---

## 🔍 Introdução

Este documento é uma referência técnica para os modelos ORM (Object-Relational Mapping) usados no projeto. Todos os modelos usam **SQLAlchemy 2.0** com suporte a ambos Flask e FastAPI.

---

## 📦 MODELO: Cliente

### Definição (Python)

```python
from datetime import datetime
from decimal import Decimal
from alfa_erp_flask.database import db


class Cliente(db.Model):
    """
    Model para Clientes do ERP
    
    Características:
    - Suporta pessoas físicas (CPF) e jurídicas (CNPJ)
    - Soft delete (não deleta, apenas marca como deletado)
    - Rastreamento de datas (created_at, updated_at)
    - Limite de crédito com saldo rastreável
    """
    
    __tablename__ = 'clientes'
    
    # Chave Primária
    id = db.Column(db.Integer, primary_key=True)
    
    # Informações Básicas
    nome = db.Column(db.String(200), nullable=False)
    tipo_pessoa = db.Column(db.String(10), nullable=False)  # FISICA ou JURIDICA
    cpf = db.Column(db.String(14), unique=True, nullable=True)
    cnpj = db.Column(db.String(18), unique=True, nullable=True)
    
    # Contato
    telefone = db.Column(db.String(20), nullable=True)
    email = db.Column(db.String(150), nullable=True)
    
    # Endereço
    endereco = db.Column(db.String(250), nullable=True)
    bairro = db.Column(db.String(100), nullable=True)
    cidade = db.Column(db.String(100), nullable=True)
    estado = db.Column(db.String(2), nullable=True)
    cep = db.Column(db.String(10), nullable=True)
    
    # Crédito
    limite_credito = db.Column(db.Numeric(12, 2), default=0.00)
    saldo = db.Column(db.Numeric(12, 2), default=0.00)
    
    # Status
    ativo = db.Column(db.Boolean, default=True, index=True)
    deletado = db.Column(db.Boolean, default=False, index=True)
    
    # Datas
    data_cadastro = db.Column(db.DateTime, default=datetime.utcnow)
    data_atualizacao = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
```

### Estrutura de Campos

| Campo | Tipo | Nullable | Unique | Index | Padrão | Descrição |
|-------|------|----------|--------|-------|--------|-----------|
| `id` | INT | ❌ | ✅ | ✅ | AUTO_INCREMENT | Identificador único |
| `nome` | VARCHAR(200) | ❌ | ❌ | ❌ | - | Nome completo/empresa |
| `tipo_pessoa` | VARCHAR(10) | ❌ | ❌ | ✅ | - | FISICA ou JURIDICA |
| `cpf` | VARCHAR(14) | ✅ | ✅ | ❌ | NULL | CPF (pessoa física) |
| `cnpj` | VARCHAR(18) | ✅ | ✅ | ❌ | NULL | CNPJ (pessoa jurídica) |
| `telefone` | VARCHAR(20) | ✅ | ❌ | ❌ | NULL | Telefone com DD |
| `email` | VARCHAR(150) | ✅ | ❌ | ❌ | NULL | Email válido |
| `endereco` | VARCHAR(250) | ✅ | ❌ | ❌ | NULL | Logradouro + número |
| `bairro` | VARCHAR(100) | ✅ | ❌ | ❌ | NULL | Bairro |
| `cidade` | VARCHAR(100) | ✅ | ❌ | ❌ | NULL | Município |
| `estado` | VARCHAR(2) | ✅ | ❌ | ❌ | NULL | UF (2 letras) |
| `cep` | VARCHAR(10) | ✅ | ❌ | ❌ | NULL | CEP (00000-000) |
| `limite_credito` | DECIMAL(12,2) | ❌ | ❌ | ❌ | 0.00 | Limite de crédito |
| `saldo` | DECIMAL(12,2) | ❌ | ❌ | ❌ | 0.00 | Saldo atual |
| `ativo` | BOOLEAN | ❌ | ❌ | ✅ | TRUE | Status ativo/inativo |
| `deletado` | BOOLEAN | ❌ | ❌ | ✅ | FALSE | Soft delete |
| `data_cadastro` | DATETIME | ❌ | ❌ | ❌ | NOW() | Data de criação |
| `data_atualizacao` | DATETIME | ❌ | ❌ | ❌ | NOW() | Data da última atualização |

### Índices

```sql
-- Índices criados automaticamente
INDEX idx_tipo_pessoa (tipo_pessoa)
INDEX idx_ativo (ativo)
INDEX idx_deletado (deletado)
```

### Métodos

#### `to_dict()`
Converte o objeto para dicionário Python.

```python
cliente = Cliente.query.get(1)
print(cliente.to_dict())
# Output:
# {
#   'id': 1,
#   'nome': 'Acme Corporation',
#   'tipo_pessoa': 'JURIDICA',
#   'email': 'contato@acme.com',
#   ...
# }
```

#### `__repr__()`
Representação em string do objeto.

```python
cliente = Cliente.query.get(1)
print(cliente)  # <Cliente 1 - Acme Corporation>
```

### Validações (Pydantic Schema)

```python
# ClienteCreate - Validações na criação
class ClienteCreate(BaseModel):
    nome: str = Field(..., min_length=1, max_length=200)
    tipo_pessoa: str  # Será validado contra ['FISICA', 'JURIDICA']
    cpf: Optional[str] = Field(None, regex=r'^\d{3}\.\d{3}\.\d{3}-\d{2}$')
    cnpj: Optional[str] = Field(None, regex=r'^\d{2}\.\d{3}\.\d{3}/\d{4}-\d{2}$')
    email: EmailStr  # Validação de email
    telefone: Optional[str] = None
    limite_credito: Decimal = Field(..., ge=0)
    
    @field_validator('tipo_pessoa')
    def tipo_pessoa_valido(cls, v):
        if v not in ['FISICA', 'JURIDICA']:
            raise ValueError('tipo_pessoa deve ser FISICA ou JURIDICA')
        return v
```

### Relações (Futuro)

```python
# Quando adicionar outras entidades:
class Cliente(db.Model):
    # ... campos existentes ...
    
    # Relação um-para-muitos (Cliente → Pedidos)
    pedidos = db.relationship('Pedido', backref='cliente', lazy='select')
    
    # Relação um-para-muitos (Cliente → Faturas)
    faturas = db.relationship('Fatura', backref='cliente', lazy='select')
```

---

## 📦 MODELO: Produto

### Definição (Python)

```python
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
```

### Estrutura de Campos

| Campo | Tipo | Nullable | Unique | Descrição |
|-------|------|----------|--------|-----------|
| `id` | INT | ❌ | ✅ | PK Auto increment |
| `codigo` | VARCHAR(50) | ❌ | ✅ | Código único do produto |
| `nome` | VARCHAR(200) | ❌ | ❌ | Nome do produto |
| `descricao` | TEXT | ✅ | ❌ | Descrição detalhada |
| `categoria_id` | INT | ✅ | ❌ | FK → categorias |
| `preco_custo` | DECIMAL(10,2) | ❌ | ❌ | Preço de custo |
| `preco_venda` | DECIMAL(10,2) | ❌ | ❌ | Preço de venda |
| `estoque_minimo` | INT | ❌ | ❌ | Mínimo para reposição |
| `estoque_atual` | INT | ❌ | ❌ | Quantidade em estoque |
| `sku` | VARCHAR(50) | ✅ | ✅ | Código de barras/SKU |
| `ativo` | BOOLEAN | ❌ | ❌ | Status ativo |
| `data_cadastro` | DATETIME | ❌ | ❌ | Data de criação |
| `data_atualizacao` | DATETIME | ❌ | ❌ | Data de atualização |
| `deletado` | BOOLEAN | ❌ | ❌ | Soft delete flag |

### Computed Properties

```python
@property
def margem_lucro(self):
    """Calcula margem de lucro em percentual"""
    if self.preco_custo == 0:
        return 0
    return ((self.preco_venda - self.preco_custo) / self.preco_custo) * 100

@property
def precisa_reposicao(self):
    """Verifica se precisa repor estoque"""
    return self.estoque_atual < self.estoque_minimo

@property
def lucro_unitario(self):
    """Lucro por unidade"""
    return self.preco_venda - self.preco_custo
```

---

## 📋 PADRÕES COMPARTILHADOS

### Soft Delete

Todos os modelos implementam **soft delete** para nunca perder dados:

```python
# Ao deletar, apenas marca como deletado
cliente.deletado = True
db.session.commit()

# Ao listar, automaticamente filtra deletados
clientes = Cliente.query.filter_by(deletado=False).all()
```

### Datas (timestamps)

Todos os modelos rastreiam criação e atualização:

```python
data_cadastro = db.Column(db.DateTime, default=datetime.utcnow)
data_atualizacao = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
```

### Status Ativo

Todos os modelos podem ser desativados:

```python
ativo = db.Column(db.Boolean, default=True, index=True)
```

### Índices para Performance

Campos frequentemente filtrados têm índices:

```python
db.Column(..., index=True)  # Criará índice no banco
```

---

## 🔗 RELACIONAMENTOS (Futuro)

### Um-para-Muitos (1:N)

```python
# Cliente tem muitos Pedidos
class Cliente(db.Model):
    pedidos = db.relationship('Pedido', backref='cliente', lazy='select')

class Pedido(db.Model):
    cliente_id = db.Column(db.Integer, db.ForeignKey('clientes.id'))
```

### Muitos-para-Um (N:1)

```python
# Produto tem uma Categoria
class Produto(db.Model):
    categoria_id = db.Column(db.Integer, db.ForeignKey('categorias.id'))
    categoria = db.relationship('Categoria', backref='produtos')
```

### Muitos-para-Muitos (N:N)

```python
# Tabela de junção
associacao_itempedido = db.Table(
    'itens_pedido',
    db.Column('pedido_id', db.Integer, db.ForeignKey('pedidos.id')),
    db.Column('produto_id', db.Integer, db.ForeignKey('produtos.id'))
)

class Pedido(db.Model):
    produtos = db.relationship('Produto', secondary=associacao_itempedido)
```

---

## 🗄️ MIGRATIONS (Alembic)

### Criar migração (após adicionar campo)

```bash
# Flask
flask db migrate -m "Adicionar campo X ao modelo Y"
flask db upgrade
```

### Ver histórico

```bash
flask db history
```

### Reverter

```bash
flask db downgrade
```

---

## 🧪 TESTES COM MODELOS

### Setup Pytest

```python
@pytest.fixture
def app():
    """Setup app para testes"""
    app = create_app('TestingConfig')
    
    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()

@pytest.fixture
def client(app):
    """Cliente de teste"""
    return app.test_client()
```

### Teste de Criação

```python
def test_criar_cliente(app):
    """Teste criar cliente"""
    with app.app_context():
        cliente = Cliente(
            nome='Teste Corp',
            tipo_pessoa='JURIDICA',
            cnpj='12.345.678/0001-90'
        )
        db.session.add(cliente)
        db.session.commit()
        
        assert cliente.id is not None
        assert cliente.nome == 'Teste Corp'
```

### Teste de Atualização

```python
def test_atualizar_cliente(app):
    """Teste atualizar cliente"""
    with app.app_context():
        cliente = Cliente(nome='Antigo')
        db.session.add(cliente)
        db.session.commit()
        
        cliente.nome = 'Novo'
        db.session.commit()
        
        reloaded = Cliente.query.get(cliente.id)
        assert reloaded.nome == 'Novo'
```

### Teste de Soft Delete

```python
def test_soft_delete(app):
    """Teste soft delete"""
    with app.app_context():
        cliente = Cliente(nome='Deletar')
        db.session.add(cliente)
        db.session.commit()
        
        cliente.deletado = True
        db.session.commit()
        
        # Original ainda existe no BD
        assert db.session.query(Cliente).filter_by(id=cliente.id).first()
        
        # Mas query padrão não retorna
        assert not db.session.query(Cliente).filter_by(deletado=False, id=cliente.id).first()
```

---

## 🔍 QUERIES COMUNS

### Filtrar Ativos
```python
Cliente.query.filter_by(ativo=True, deletado=False).all()
```

### Ordenar por Data
```python
Cliente.query.order_by(Cliente.data_cadastro.desc()).all()
```

### Contar Total
```python
Cliente.query.filter_by(deletado=False).count()
```

### Paginação
```python
page = 1
per_page = 10
clientes = Cliente.query.filter_by(deletado=False).paginate(page=page, per_page=per_page)
```

### Buscar por Email
```python
Cliente.query.filter_by(email='contato@acme.com').first()
```

### Listar com Limite
```python
Cliente.query.limit(10).all()
```

### Buscar com IN
```python
Cliente.query.filter(Cliente.id.in_([1, 2, 3])).all()
```

---

## 📈 PERFORMANCE

### Índices Recomendados

```sql
-- Já criados nos modelos
CREATE INDEX idx_cliente_tipo_pessoa ON clientes(tipo_pessoa);
CREATE INDEX idx_cliente_ativo ON clientes(ativo);
CREATE INDEX idx_cliente_deletado ON clientes(deletado);

-- Adicionais recomendados
CREATE INDEX idx_cliente_email ON clientes(email);
CREATE INDEX idx_cliente_data_cadastro ON clientes(data_cadastro);
```

### Query Optimization

```python
# ❌ Ruim - N+1 query problem
for cliente in clientes:
    print(cliente.pedidos)  # Query por cliente

# ✅ Bom - Eager loading
clientes = Cliente.query.options(db.joinedload(Cliente.pedidos)).all()
```

---

## 🔗 Próximas Leituras

- [11-FLASK_ARQUITETURA_PADRAO.md](11-FLASK_ARQUITETURA_PADRAO.md)
- [13-FASTAPI_ARQUITETURA_PADRAO.md](13-FASTAPI_ARQUITETURA_PADRAO.md)
- [18-GUIA_ADICIONAR_NOVO_MODULO.md](18-GUIA_ADICIONAR_NOVO_MODULO.md)
- [19-API_ENDPOINTS_COMPLETA.md](19-API_ENDPOINTS_COMPLETA.md)

---

**Data:** 10 de janeiro de 2026  
**Framework:** SQLAlchemy 2.0.45  
**Status:** ✅ Referência Completa  
**Próxima Atualização:** Quando novos modelos forem adicionados
