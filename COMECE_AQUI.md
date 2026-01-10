# COMECE_AQUI — Guia Rápido de Início

**Objetivo:** Rodar os dois projetos (Flask e FastAPI) localmente em 5 minutos.

---

## 📋 Pré-requisitos

- ✓ Python 3.12.11 instalado
- ✓ PowerShell (Windows) ou bash (Linux/Mac)
- ✓ `uv` instalado (gerenciador de pacotes)
- ✓ Esse repositório clonado

---

## 🚀 Inicio rápido (5 minutos)

### 1️⃣ Terminal 1: Rodar Flask

```powershell
cd c:\fenix\markitdown
. .venv-flask-3.12\Scripts\Activate.ps1
cd packages\alfa_erp_flask

# Rodar servidor
flask run --reload
```

✓ **Resultado esperado:**
```
 * Running on http://127.0.0.1:5000
 * Debug mode: on
```

**Acesso:** http://localhost:5000

---

### 2️⃣ Terminal 2: Rodar FastAPI

```powershell
cd c:\fenix\markitdown
. .venv-fastapi-3.12-opt\Scripts\Activate.ps1
cd packages\alfa_erp_fastapi_3p12_opt

# Rodar servidor
uvicorn alfa_erp_fastapi_opt.main:app --reload --port 8000
```

✓ **Resultado esperado:**
```
Uvicorn running on http://127.0.0.1:8000
Press CTRL+C to quit
```

**Acesso:** http://localhost:8000  
**Docs:** http://localhost:8000/docs ← 🔥 Swagger UI interativo

---

## 🧪 Testar as APIs

### Criar um cliente (via curl ou Postman)

**Flask:**
```bash
curl -X POST http://localhost:5000/api/v1/clientes \
  -H "Content-Type: application/json" \
  -d '{
    "codigo": "CLI001",
    "nome": "Empresa XYZ",
    "email": "contato@xyz.com",
    "tipo": "PJ",
    "cpf_cnpj": "12345678000100",
    "endereco": "Rua A, 123",
    "numero": "123",
    "bairro": "Centro",
    "cidade": "São Paulo",
    "estado": "SP",
    "cep": "01000000",
    "limite_credito": 10000.0
  }'
```

**FastAPI:**
```bash
curl -X POST http://localhost:8000/api/v1/clientes \
  -H "Content-Type: application/json" \
  -d '{
    "codigo": "CLI001",
    "nome": "Empresa XYZ",
    "email": "contato@xyz.com",
    ...
  }'
```

✓ **Ambos retornam:**
```json
{
  "id": 1,
  "codigo": "CLI001",
  "nome": "Empresa XYZ",
  "email": "contato@xyz.com",
  ...
  "criado_em": "2026-01-09T23:45:00"
}
```

---

## 📊 Rodar testes

### Flask
```powershell
cd packages\alfa_erp_flask
pytest -v
```

### FastAPI
```powershell
cd packages\alfa_erp_fastapi_3p12_opt
pytest -v
```

✓ **Ambos devem passar com 100%**

---

## 📚 Documentação

Após rodar, leia nessa ordem:

1. **[SUMARIO_EXECUTIVO_DESENVOLVIMENTO.md](SUMARIO_EXECUTIVO_DESENVOLVIMENTO.md)**
   - Visão geral do que foi desenvolvido
   - Estrutura de arquivos
   - Próximos passos

2. **[GUIA_DESEMPENHO_COMPARATIVO.md](GUIA_DESEMPENHO_COMPARATIVO.md)**
   - Diferenças Flask vs FastAPI
   - Padrões de código
   - Decisões arquiteturais

3. **[DESENVOLVIMENTO_FLASK.md](DESENVOLVIMENTO_FLASK.md)**
   - Como Flask foi estruturado
   - Padrões adotados
   - Como adicionar novos módulos em Flask

4. **[DESENVOLVIMENTO_FASTAPI_3.12.md](DESENVOLVIMENTO_FASTAPI_3.12.md)**
   - Como FastAPI foi estruturado
   - Padrões adotados
   - Como adicionar novos módulos em FastAPI

---

## 🔍 Explorar as APIs

### Flask (localhost:5000)

```
GET  http://localhost:5000/
→ Info da app

GET  http://localhost:5000/health
→ Status OK

GET  http://localhost:5000/api/v1/clientes
→ Listar clientes (com paginação)

POST http://localhost:5000/api/v1/clientes
→ Criar cliente

GET  http://localhost:5000/api/v1/clientes/1
→ Obter cliente #1

PUT  http://localhost:5000/api/v1/clientes/1
→ Atualizar cliente #1

DELETE http://localhost:5000/api/v1/clientes/1
→ Deletar cliente #1 (soft delete)

GET http://localhost:5000/api/v1/clientes/1/credito
→ Consultar crédito do cliente #1
```

### FastAPI (localhost:8000)

**Mesmas rotas que Flask**, mas com bonus:

```
GET http://localhost:8000/docs
→ Swagger UI completo (tester interativo!)

GET http://localhost:8000/redoc
→ ReDoc (documentação limpa)

GET http://localhost:8000/openapi.json
→ OpenAPI 3.0 spec (importar em outras tools)
```

---

## 🏗️ Estrutura dos projetos

```
packages/alfa_erp_flask/
├── src/alfa_erp_flask/
│   ├── models/       (ORM SQLAlchemy)
│   ├── schemas/      (Pydantic validação)
│   ├── services/     (Lógica de negócio)
│   ├── routes/       (Endpoints Flask)
│   ├── app.py        (Aplicação principal)
│   └── config.py     (Configurações)
└── tests/            (Testes pytest)

packages/alfa_erp_fastapi_3p12_opt/  (Estrutura idêntica)
├── src/alfa_erp_fastapi_opt/
│   ├── models/
│   ├── schemas/
│   ├── services/
│   ├── routes/       (Endpoints FastAPI async)
│   ├── main.py       (Aplicação principal)
│   └── config.py
└── tests/
```

**Diferença:** FastAPI usa `async/await` nas rotas; services são compatíveis 100%.

---

## 🔧 Comandos úteis

### Ativar ambientes

```powershell
# Flask
. .venv-flask-3.12\Scripts\Activate.ps1

# FastAPI
. .venv-fastapi-3.12-opt\Scripts\Activate.ps1
```

### Instalar pacotes adicionais

```powershell
# Flask
uv pip install <package>

# FastAPI
uv pip install <package>
```

### Ver versões instaladas

```powershell
pip list
```

### Formatar código

```powershell
# Flask
cd packages\alfa_erp_flask
black src/ tests/
isort src/ tests/

# FastAPI
cd packages\alfa_erp_fastapi_3p12_opt
black src/ tests/
isort src/ tests/
```

### Lint (verificar erros)

```powershell
ruff check src/
ruff check src/ --fix  # Corrige automaticamente
```

---

## 🐛 Troubleshooting

### "Ambiente não encontrado"
```powershell
# Recriar ambientes
uv venv .venv-flask-3.12 --python=3.12
uv venv .venv-fastapi-3.12-opt --python=3.12
```

### "Módulo não encontrado"
```powershell
# Reinstalar
uv pip install -e packages/alfa_erp_flask
uv pip install -e packages/alfa_erp_fastapi_3p12_opt
```

### "Porta 5000/8000 ocupada"
```powershell
# Verificar processo
netstat -ano | findstr :5000
netstat -ano | findstr :8000

# Matar processo (Windows)
taskkill /PID <pid> /F
```

---

## 📈 Próximas fases

1. **Benchmarks** (próximo)
   - Comparar performance Flask vs FastAPI
   - Coletar métricas
   - Gerar relatório

2. **Adicionar módulos**
   - Vendas
   - NFe
   - Compras
   - Estoque

3. **Otimizações**
   - Cache com Redis
   - Connection pooling
   - Async em services (FastAPI)

4. **Produção**
   - Docker / Docker Compose
   - CI/CD
   - Monitoring

---

## ✅ Checklist

- [ ] Rodar Flask com sucesso
- [ ] Rodar FastAPI com sucesso
- [ ] Criar um cliente em ambos
- [ ] Rodar testes (ambos passam)
- [ ] Acessar Swagger UI do FastAPI (`/docs`)
- [ ] Ler `SUMARIO_EXECUTIVO_DESENVOLVIMENTO.md`
- [ ] Ler `GUIA_DESEMPENHO_COMPARATIVO.md`

---

## 🎉 Pronto!

Você agora tem:
- ✓ 2 projetos funcionais (Flask + FastAPI)
- ✓ Código bem documentado
- ✓ Testes implementados
- ✓ APIs idênticas (compatibilidade garantida)
- ✓ Infraestrutura para adicionar mais módulos

**Próximo passo:** Ler a documentação e começar a adicionar novos módulos!

---

**Dúvidas?** Veja os arquivos `.md` na raiz do projeto.

**Data:** 9 de janeiro de 2026  
**Versão:** 1.0 (Alfa)
