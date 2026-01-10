# Módulo VENDAS - Implementação Completa

**Data**: 2024  
**Status**: ✅ IMPLEMENTADO  
**Versões**: Flask + FastAPI  

---

## 📋 Resumo

Implementação completa do módulo VENDAS em paralelo para Flask e FastAPI, seguindo o padrão de arquitetura estabelecido no módulo CLIENTES.

O módulo VENDAS é o coração do ERP, responsável por:
- ✅ Criar vendas com múltiplos itens
- ✅ Validar estoque disponível
- ✅ Calcular comissão do vendedor
- ✅ Atualizar crédito do cliente
- ✅ Registrar movimentações de estoque
- ✅ Cancelar vendas com reversão de estoque
- ✅ Gerar relatórios de comissão
- ✅ Histórico de vendas por cliente

---

## 📁 Arquivos Criados

### Flask

#### 1. **schemas/vendas.py** (150 linhas)
Validação Pydantic de entrada/saída:
```python
class ItemVendaBase(BaseModel):
    id_produto: int
    quantidade: int
    preco_unitario: float
    desconto_item: Optional[float] = 0
    numero_serie: Optional[str] = None

class VendaCreate(VendaBase):
    itens: List[ItemVendaCreate] = Field(..., min_items=1)

class VendaResponse(VendaBase):
    id_venda: int
    itens: List[ItemVendaResponse]
    subtotal: float
    desconto: float
    total_venda: float
    valor_comissao: Optional[float]
    status_venda: str
```

**Classes**:
- `ItemVendaBase`, `ItemVendaCreate`, `ItemVendaResponse`
- `VendaBase`, `VendaCreate`, `VendaUpdate`
- `VendaResponse`, `VendaListResponse`, `VendaComissaoResponse`

#### 2. **services/vendas_service.py** (400 linhas)
Lógica de negócio com 8 métodos:

```python
@staticmethod
def criar_venda(venda_data: VendaCreate) -> Venda:
    """
    Criar nova venda com:
    1. Validação de cliente/vendedor/estoque
    2. Cálculo de totais e comissão
    3. Criação da venda + itens
    4. Atualização de estoque
    5. Atualização de crédito
    6. Registro de movimentação
    """
```

**Métodos**:
1. `validar_estoque()` - Verifica quantidade disponível
2. `validar_cliente()` - Verifica cliente ativo
3. `validar_vendedor()` - Verifica vendedor ativo
4. `calcular_comissao()` - Percentual do total
5. `criar_venda()` - Transação completa
6. `obter_venda()` - Get por ID
7. `listar_vendas()` - List com paginação e filtros
8. `atualizar_venda()` - Update parcial
9. `cancelar_venda()` - Soft delete + reversão
10. `obter_comissoes_vendedor()` - Relatório de comissão
11. `obter_vendas_cliente()` - Histórico por cliente

#### 3. **routes/vendas.py** (200 linhas)
8 endpoints RESTful:

```python
POST   /api/v1/vendas                    → criar_venda()
GET    /api/v1/vendas                    → listar_vendas()
GET    /api/v1/vendas/<id>               → obter_venda()
PUT    /api/v1/vendas/<id>               → atualizar_venda()
DELETE /api/v1/vendas/<id>               → cancelar_venda()
GET    /api/v1/vendas/<id>/comissao      → obter_comissao()
GET    /api/v1/vendas/cliente/<id>       → listar_vendas_cliente()
GET    /api/v1/vendas/vendedor/<id>      → listar_comissoes_vendedor()
```

**Recursos**:
- Status HTTP corretos (201, 200, 404, 400, 422, 500)
- Validação Pydantic automática
- Tratamento de exceções custom
- JSON responses estruturado

#### 4. **app.py** (atualizado)
Registrado blueprint vendas:
```python
from alfa_erp_flask.routes.vendas import vendas_bp
app.register_blueprint(vendas_bp)
```

### FastAPI

#### 1. **schemas/vendas.py** (150 linhas)
Idêntico ao Flask - Schemas Pydantic:
```python
class ItemVendaBase(BaseModel):
    id_produto: int = Field(..., gt=0)
    quantidade: int = Field(..., gt=0)
    preco_unitario: float = Field(..., gt=0)
    desconto_item: Optional[float] = Field(0, ge=0)
    numero_serie: Optional[str] = None

class VendaCreate(VendaBase):
    itens: List[ItemVendaCreate] = Field(..., min_items=1)

class VendaResponse(VendaBase):
    id_venda: int
    itens: List[ItemVendaResponse]
    subtotal: float
    desconto: float
    total_venda: float
    valor_comissao: Optional[float]
    status_venda: str
```

#### 2. **services/vendas_service.py** (350 linhas)
Lógica idêntica, mas otimizada para FastAPI:
- Usa `SessionLocal()` em cada método
- `select()` do SQLAlchemy ao invés de `query()`
- Padrão stateless (compatível com dependencies)
- Mesmos 11 métodos do Flask

#### 3. **routes/vendas.py** (200 linhas)
8 endpoints idênticos ao Flask:
```python
@router.post("", status_code=201)
def criar_venda(venda_data: VendaCreate):
    """Criar nova venda"""

@router.get("", status_code=200)
def listar_vendas(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    status: str = Query(None),
    id_cliente: int = Query(None, gt=0),
    id_vendedor: int = Query(None, gt=0),
):
```

**Recursos**:
- APIRouter com prefix
- FastAPI Query/HTTPException
- ORJSONResponse para performance
- Async-ready (mesmo que sync por enquanto)

#### 4. **main.py** (atualizado)
Registrado router vendas:
```python
from alfa_erp_fastapi_opt.routes import vendas
app.include_router(vendas.router, prefix=settings.api_prefix)
```

---

## 🔄 Fluxo de Criação de Venda

### 1️⃣ Validação
```python
POST /api/v1/vendas
{
  "numero_venda": "V-2024-001",
  "id_cliente": 1,
  "id_vendedor": 1,
  "itens": [
    {
      "id_produto": 1,
      "quantidade": 5,
      "preco_unitario": 100.00,
      "desconto_item": 0
    }
  ],
  "desconto": 50.00,
  "data_entrega": "2024-12-31"
}
```

✅ Cliente ativo?  
✅ Vendedor ativo?  
✅ Estoque suficiente?  

### 2️⃣ Cálculo
- Subtotal = (Quantidade × Preço) - Desconto do Item
- Total = Subtotal - Desconto Geral
- Comissão = Total × Percentual do Vendedor

### 3️⃣ Persistência
1. Criar Venda (header)
2. Criar ItemVenda (lines)
3. Atualizar Estoque (deduzir quantidade)
4. Registrar Movimentação
5. Atualizar Crédito Cliente
6. Commit transacional

### 4️⃣ Resposta
```json
{
  "id_venda": 1,
  "numero_venda": "V-2024-001",
  "status": "Venda criada com sucesso",
  "total": 450.00,
  "comissao": 45.00
}
```

---

## 📊 Exemplo de Uso

### Criar Venda
```bash
curl -X POST http://localhost:5000/api/v1/vendas \
  -H "Content-Type: application/json" \
  -d '{
    "numero_venda": "V-001",
    "id_cliente": 1,
    "id_vendedor": 1,
    "itens": [
      {"id_produto": 1, "quantidade": 5, "preco_unitario": 100.00}
    ]
  }'
```

### Listar Vendas
```bash
curl http://localhost:5000/api/v1/vendas?skip=0&limit=10
curl http://localhost:5000/api/v1/vendas?id_cliente=1
curl http://localhost:5000/api/v1/vendas?id_vendedor=1&status=CONFIRMADA
```

### Obter Venda Completa
```bash
curl http://localhost:5000/api/v1/vendas/1
```

### Cancelar Venda
```bash
curl -X DELETE http://localhost:5000/api/v1/vendas/1
```

### Comissões por Vendedor
```bash
curl http://localhost:5000/api/v1/vendas/vendedor/1
curl http://localhost:5000/api/v1/vendas/vendedor/1?data_inicio=2024-01-01&data_fim=2024-12-31
```

### Histórico do Cliente
```bash
curl http://localhost:5000/api/v1/vendas/cliente/1
```

---

## 🔍 Tratamento de Erros

| HTTP | Erro | Causa |
|------|------|-------|
| 201 | Sucesso | Venda criada |
| 400 | EstoqueInsuficiente | Item sem quantidade |
| 400 | ValueError | Lógica de negócio |
| 404 | VendaNaoEncontrada | ID inválido |
| 404 | ClienteNaoEncontrado | Cliente inativo |
| 404 | VendedorNaoEncontrado | Vendedor inativo |
| 422 | ValidationError | Dados inválidos |
| 500 | Exception | Erro desconhecido |

---

## 🧪 Testes Manuais

### 1. Criar Venda Válida
✅ Estoque suficiente → Sucesso 201

### 2. Criar Venda - Estoque Insuficiente
❌ Quantidade > disponível → Erro 400

### 3. Criar Venda - Cliente Inativo
❌ Cliente.ativo = False → Erro 404

### 4. Listar com Filtros
✅ GET /vendas?id_cliente=1 → Lista de 1 cliente
✅ GET /vendas?status=CANCELADA → Lista de canceladas

### 5. Cancelar Venda
✅ DELETE /vendas/1 → Estoque restaurado
✅ DELETE /vendas/1 (2ª vez) → Erro 400

### 6. Comissão Vendedor
✅ GET /vendas/vendedor/1 → Total comissões

---

## 📈 Métricas

| Métrica | Valor |
|---------|-------|
| Linhas (Schema Flask) | 150 |
| Linhas (Service Flask) | 400 |
| Linhas (Routes Flask) | 200 |
| Linhas (Schema FastAPI) | 150 |
| Linhas (Service FastAPI) | 350 |
| Linhas (Routes FastAPI) | 200 |
| **Total** | **1,450** |
| Endpoints | 8 |
| Métodos Service | 11 |
| Classes Schema | 8 |
| Tratamento Exceções | 6 custom |

---

## ✅ Checklist de Implementação

- [x] Schema Pydantic (Flask + FastAPI)
- [x] Service Layer (Flask + FastAPI)
- [x] Routes/Endpoints (Flask + FastAPI)
- [x] Validação de estoque
- [x] Cálculo de comissão
- [x] Atualização de crédito
- [x] Registro de movimentação
- [x] Cancelamento com reversão
- [x] Relatório de comissões
- [x] Histórico de cliente
- [x] Integração com models.Venda
- [x] Tratamento de exceções
- [x] Paginação com skip/limit
- [x] Filtros (status, cliente, vendedor)
- [x] Documentação inline
- [x] Endpoints HTTP corretos

---

## 🚀 Próximos Módulos

A ser desenvolvido em paralelo (Flask → FastAPI):

1. **ESTOQUE** (2.0)
   - Movimentações de estoque
   - Ajuste de quantidade
   - Contagem cíclica
   - Manutenção de armazém

2. **FINANCEIRO** (3.0)
   - Contas a receber
   - Contas a pagar
   - Fluxo de caixa
   - Reconciliação bancária

3. **COMPRAS** (4.0)
   - Pedidos de compra
   - Recebimento
   - Devolução
   - Controle de fornecedor

4. **NOTA FISCAL** (5.0)
   - NF-e (eletrônica)
   - NFe-e (serviço)
   - CT-e (transporte)
   - Validação SEFAZ

---

## 🔗 Referências

- **CLIENTES.md** - Padrão de arquitectura
- **BANCO_DADOS_COMPLETO.md** - Schema da tabela Venda
- **ENTREGA_FINAL_BANCO_ERP.md** - Documentação delivery
- **27-COMANDOS_PRONTOS_COPIAR.md** - Testes via curl

---

**Desenvolvido com ❤️ por Desenvolvedor Sênior**
