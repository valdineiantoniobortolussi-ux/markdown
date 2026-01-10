# 🚀 FLASK QUICKSTART — Como Rodar e Testar

**Data:** 10 de janeiro de 2026

---

## ⚡ TL;DR (30 segundos)

```powershell
# Ativar ambiente
. .venv-flask-3.12\Scripts\Activate.ps1

# Navegar
cd packages\alfa_erp_flask

# Rodar
flask run

# Abrir navegador
# http://localhost:5000
```

---

## 📋 Pré-requisitos

- ✅ Python 3.12.11 instalado
- ✅ Ambiente virtual `.venv-flask-3.12` criado
- ✅ Dependências instaladas
- ✅ MySQL rodando (opcional para testes simples)

---

## 🚀 Passo 1: Ativar Ambiente Virtual

### Windows PowerShell

```powershell
. .venv-flask-3.12\Scripts\Activate.ps1
```

**Você verá:**
```
(.venv-flask-3.12) PS C:\fenix\markitdown>
```

### Verificar ativação

```powershell
python --version
# Esperado: Python 3.12.11
```

---

## 📁 Passo 2: Navegar até Projeto Flask

```powershell
cd packages\alfa_erp_flask
```

**Verificar:**
```powershell
ls -la
# Deve ver: src/ tests/ pyproject.toml README.md
```

---

## 🏃 Passo 3: Rodar Flask

### Opção A: Desenvolvimento (com reload automático)

```powershell
flask run --reload
```

**Esperado:**
```
 * Serving Flask app 'alfa_erp_flask.app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
 * Press CTRL+C to quit
 * Restarting with reloader
```

### Opção B: Produção (sem reload)

```powershell
flask run
```

### Opção C: Porta diferente

```powershell
flask run --port 8001
```

---

## 🌐 Passo 4: Testar no Navegador

Abra em seu navegador:

```
http://localhost:5000
```

**Esperado:**
```json
{
  "message": "Bem-vindo ao Alfa ERP Flask!",
  "version": "1.0.0",
  "status": "running"
}
```

---

## 🧪 Passo 5: Testar Endpoints

### Listar clientes

```powershell
curl http://localhost:5000/api/v1/clientes
```

### Criar cliente

```powershell
curl -X POST http://localhost:5000/api/v1/clientes `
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
curl http://localhost:5000/api/v1/clientes/1
```

### Atualizar cliente

```powershell
curl -X PUT http://localhost:5000/api/v1/clientes/1 `
  -H "Content-Type: application/json" `
  -d '{
    "nome": "Cliente Atualizado"
  }'
```

### Deletar cliente

```powershell
curl -X DELETE http://localhost:5000/api/v1/clientes/1
```

---

## ✅ Passo 6: Rodar Testes

```powershell
pytest tests/test_clientes_api.py -v
```

**Esperado:**
```
test_criar_cliente PASSED
test_listar_clientes PASSED
test_obter_cliente PASSED
test_atualizar_cliente PASSED
test_deletar_cliente PASSED
test_consultar_credito PASSED
test_criar_cliente_duplicado PASSED
test_listar_com_paginacao PASSED

====== 8 passed in 0.45s ======
```

---

## 🔍 Verificar Estrutura

```powershell
# Ver rotas registradas
flask routes

# Esperado:
# Endpoint                    Methods  Rule
# ─────────────────────────────────────────────────
# clientes.criar_cliente      POST     /api/v1/clientes
# clientes.listar_clientes    GET      /api/v1/clientes
# clientes.obter_cliente      GET      /api/v1/clientes/<int:id>
# clientes.atualizar_cliente  PUT      /api/v1/clientes/<int:id>
# clientes.deletar_cliente    DELETE   /api/v1/clientes/<int:id>
# clientes.consultar_credito  GET      /api/v1/clientes/<int:id>/credito
# static                      GET      /static/<path:filename>
```

---

## 🛠️ Variáveis de Ambiente

### Criar arquivo `.env`

```bash
FLASK_APP=alfa_erp_flask.app
FLASK_ENV=development
FLASK_DEBUG=True
DATABASE_URL=sqlite:///./alfa_erp.db
```

### Carregar variáveis

```powershell
# Dentro do projeto
$env:FLASK_ENV = "development"
$env:FLASK_DEBUG = "True"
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

### 3. Atualize DATABASE_URL em `config.py`

```python
# De:
SQLALCHEMY_DATABASE_URI = 'sqlite:///./alfa_erp.db'

# Para:
SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://erp_user:erp_password_123@localhost:3306/alfa_erp'
```

### 4. Reinicie Flask

```powershell
flask run --reload
```

---

## ⏹️ Parar Flask

```powershell
# Pressione Ctrl+C no terminal onde Flask está rodando
```

---

## 🐛 Troubleshooting

### Erro: "No module named 'alfa_erp_flask'"

**Solução:**
```powershell
# Instale o pacote em modo desenvolvimento
uv pip install -e .
```

### Erro: "Port 5000 is already in use"

**Solução:**
```powershell
# Use porta diferente
flask run --port 8001

# Ou mate o processo
netstat -aon | findstr :5000
taskkill /PID <PID> /F
```

### Erro: "Database file not found"

**Solução:**
```powershell
# Flask criará automaticamente ao primeiro acesso
# Ou force criação:
flask shell
# Dentro do shell:
>>> from alfa_erp_flask.database import db
>>> db.create_all()
```

### Erro: "ModuleNotFoundError: No module named 'email_validator'"

**Solução:**
```powershell
uv pip install email-validator
```

---

## 📊 Estrutura do Projeto

```
packages/alfa_erp_flask/
├── src/alfa_erp_flask/
│   ├── app.py                 ← Factory pattern
│   ├── config.py              ← Configurações
│   ├── database.py            ← SQLAlchemy
│   ├── models/clientes.py     ← ORM
│   ├── schemas/clientes.py    ← Validação
│   ├── services/clientes_service.py ← Lógica
│   └── routes/clientes.py     ← Endpoints
├── tests/test_clientes_api.py ← Testes
└── pyproject.toml             ← Dependências
```

---

## 🔗 Próximas Leituras

- [11-FLASK_ARQUITETURA_PADRAO.md](11-FLASK_ARQUITETURA_PADRAO.md) — Como Flask foi estruturado
- [15-ANALISE_COMPARATIVA_FLASK_VS_FASTAPI.md](15-ANALISE_COMPARATIVA_FLASK_VS_FASTAPI.md) — Flask vs FastAPI
- [18-GUIA_ADICIONAR_NOVO_MODULO.md](18-GUIA_ADICIONAR_NOVO_MODULO.md) — Como adicionar novo módulo

---

## ✅ Checklist

- [ ] Ambiente virtual ativado
- [ ] Flask rodando
- [ ] Navegador abrindo http://localhost:5000
- [ ] Endpoints respondendo
- [ ] Testes passando (8/8)
- [ ] Pronto para desenvolvimento!

---

**Data:** 10 de janeiro de 2026  
**Framework:** Flask 3.0.3  
**Python:** 3.12.11  
**Status:** ✅ Pronto para usar
