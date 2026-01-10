# ⚡ FASTAPI QUICKSTART — Como Rodar e Testar

**Data:** 10 de janeiro de 2026

---

## ⚡ TL;DR (30 segundos)

```powershell
# Ativar ambiente
. .venv-fastapi-3.12-opt\Scripts\Activate.ps1

# Navegar
cd packages\alfa_erp_fastapi_3p12_opt

# Rodar
uvicorn alfa_erp_fastapi_opt.main:app --reload

# Abrir navegador
# http://localhost:8000/docs
```

---

## 📋 Pré-requisitos

- ✅ Python 3.12.11 instalado
- ✅ Ambiente virtual `.venv-fastapi-3.12-opt` criado
- ✅ Dependências instaladas
- ✅ MySQL rodando (opcional para testes simples)

---

## 🚀 Passo 1: Ativar Ambiente Virtual

### Windows PowerShell

```powershell
. .venv-fastapi-3.12-opt\Scripts\Activate.ps1
```

**Você verá:**
```
(.venv-fastapi-3.12-opt) PS C:\fenix\markitdown>
```

### Verificar ativação

```powershell
python --version
# Esperado: Python 3.12.11
```

---

## 📁 Passo 2: Navegar até Projeto FastAPI

```powershell
cd packages\alfa_erp_fastapi_3p12_opt
```

**Verificar:**
```powershell
ls -la
# Deve ver: src/ tests/ pyproject.toml README.md
```

---

## 🏃 Passo 3: Rodar FastAPI

### Opção A: Desenvolvimento (com reload automático)

```powershell
uvicorn alfa_erp_fastapi_opt.main:app --reload
```

**Esperado:**
```
INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     Application startup complete
```

### Opção B: Produção (sem reload)

```powershell
uvicorn alfa_erp_fastapi_opt.main:app
```

### Opção C: Porta diferente

```powershell
uvicorn alfa_erp_fastapi_opt.main:app --reload --port 8001
```

### Opção D: Host diferente

```powershell
uvicorn alfa_erp_fastapi_opt.main:app --reload --host 0.0.0.0
```

---

## 🌐 Passo 4: Testar no Navegador

### API Root

```
http://localhost:8000
```

**Esperado:**
```json
{
  "message": "Bem-vindo ao Alfa ERP FastAPI!",
  "version": "1.0.0",
  "status": "running"
}
```

### Documentação Automática (Swagger UI)

```
http://localhost:8000/docs
```

✨ **Você verá interface interativa com todos os endpoints!**

### Documentação Alternativa (ReDoc)

```
http://localhost:8000/redoc
```

### Schema OpenAPI

```
http://localhost:8000/openapi.json
```

---

## 🧪 Passo 5: Testar Endpoints

### Listar clientes

```powershell
curl http://localhost:8000/api/v1/clientes
```

### Criar cliente

```powershell
curl -X POST http://localhost:8000/api/v1/clientes `
  -H "Content-Type: application/json" `
  -d '{
    "codigo": "CLI001",
    "nome": "Cliente Teste",
    "email": "teste@example.com",
    "telefone": "(11) 98765-4321"
  }'
```

### Obter cliente

```powershell
curl http://localhost:8000/api/v1/clientes/1
```

### Atualizar cliente

```powershell
curl -X PUT http://localhost:8000/api/v1/clientes/1 `
  -H "Content-Type: application/json" `
  -d '{
    "nome": "Cliente Atualizado"
  }'
```

### Deletar cliente

```powershell
curl -X DELETE http://localhost:8000/api/v1/clientes/1
```

### Consultar crédito

```powershell
curl http://localhost:8000/api/v1/clientes/1/credito
```

---

## ✅ Passo 6: Rodar Testes

```powershell
pytest tests/test_clientes_api.py -v
```

### Com cobertura

```powershell
pytest tests/test_clientes_api.py -v --cov=src
```

### Com output detalhado

```powershell
pytest tests/test_clientes_api.py -vv -s
```

---

## 🔍 Verificar Estrutura

```powershell
# Ver app info
python -c "from alfa_erp_fastapi_opt.main import app; print([r.path for r in app.routes])"

# Esperado:
# ['/api/v1/clientes', '/api/v1/clientes/{cliente_id}', '/api/v1/clientes/{cliente_id}/credito', '/health', '/', '/docs', '/redoc', '/openapi.json']
```

---

## 🛠️ Variáveis de Ambiente

### Criar arquivo `.env`

```bash
DATABASE_URL=sqlite:///./alfa_erp_fastapi.db
DEBUG=True
LOG_LEVEL=debug
```

### Carregar variáveis

```powershell
# PowerShell
$env:DEBUG = "True"
```

---

## 🐳 Se precisar MySQL

### 1. Verifique Docker

```powershell
docker ps
```

### 2. Inicie MySQL (se não estiver rodando)

```bash
cd docker-mysql
docker-compose up -d
```

### 3. Instale driver MySQL

```powershell
uv pip install aiomysql
```

### 4. Atualize DATABASE_URL em `.env`

```bash
DATABASE_URL=mysql+aiomysql://erp_user:erp_password_123@localhost:3306/alfa_erp
```

### 5. Reinicie FastAPI

```powershell
uvicorn alfa_erp_fastapi_opt.main:app --reload
```

---

## ⏹️ Parar FastAPI

```powershell
# Pressione Ctrl+C no terminal onde Uvicorn está rodando
```

---

## 🚀 Performance

FastAPI é ~3-5x mais rápido que Flask:

```
Flask:  ~100 req/s
FastAPI: ~300-500 req/s
```

Otimizações incluídas:
- ✅ **ORJSONResponse** (+30% JSON)
- ✅ **Async/await** nativo
- ✅ **Connection pooling**
- ✅ **Pydantic v2.12.5** (latest)

---

## 🐛 Troubleshooting

### Erro: "No module named 'alfa_erp_fastapi_opt'"

**Solução:**
```powershell
# Instale o pacote em modo desenvolvimento
uv pip install -e .
```

### Erro: "Port 8000 is already in use"

**Solução:**
```powershell
# Use porta diferente
uvicorn alfa_erp_fastapi_opt.main:app --reload --port 8001

# Ou mate o processo
netstat -aon | findstr :8000
taskkill /PID <PID> /F
```

### Erro: "Module not found: 'aiomysql'"

**Solução:**
```powershell
uv pip install aiomysql
```

### Erro: "Cannot find module in tests"

**Solução:**
```powershell
# Instale pytest-asyncio
uv pip install pytest-asyncio
```

---

## 📊 Estrutura do Projeto

```
packages/alfa_erp_fastapi_3p12_opt/
├── src/alfa_erp_fastapi_opt/
│   ├── main.py                ← App FastAPI
│   ├── config.py              ← Pydantic Settings
│   ├── database.py            ← SQLAlchemy + DI
│   ├── models/clientes.py     ← ORM
│   ├── schemas/clientes.py    ← Validação
│   ├── services/clientes_service.py ← Lógica
│   └── routes/clientes.py     ← Endpoints async
├── tests/test_clientes_api.py ← Testes async
└── pyproject.toml             ← Dependências
```

---

## 🎁 Funcionalidades FastAPI

### 1. Documentação Automática
- ✅ Swagger UI em `/docs`
- ✅ ReDoc em `/redoc`
- ✅ OpenAPI schema em `/openapi.json`

### 2. Validação Automática
- ✅ Request validation (Pydantic)
- ✅ Response validation
- ✅ Error handling

### 3. Performance
- ✅ Async/await
- ✅ ORJSONResponse
- ✅ Connection pooling

### 4. Developer Experience
- ✅ IDE autocomplete
- ✅ Type checking
- ✅ Built-in validation

---

## 🔗 Próximas Leituras

- [13-FASTAPI_ARQUITETURA_PADRAO.md](13-FASTAPI_ARQUITETURA_PADRAO.md) — Como FastAPI foi estruturado
- [15-ANALISE_COMPARATIVA_FLASK_VS_FASTAPI.md](15-ANALISE_COMPARATIVA_FLASK_VS_FASTAPI.md) — FastAPI vs Flask
- [18-GUIA_ADICIONAR_NOVO_MODULO.md](18-GUIA_ADICIONAR_NOVO_MODULO.md) — Como adicionar novo módulo

---

## ✅ Checklist

- [ ] Ambiente virtual ativado
- [ ] FastAPI rodando
- [ ] Navegador abrindo http://localhost:8000/docs
- [ ] Swagger UI visível com todos endpoints
- [ ] Endpoints respondendo
- [ ] Pronto para desenvolvimento!

---

**Data:** 10 de janeiro de 2026  
**Framework:** FastAPI 0.128.0 (latest)  
**Server:** Uvicorn 0.40.0  
**Python:** 3.12.11  
**Status:** ✅ Pronto para usar
