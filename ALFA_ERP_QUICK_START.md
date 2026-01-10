# ALFA ERP - Guia Rápido de Início

## ✅ Configuração Completa

**Data:** 9 de janeiro de 2026  
**Python:** 3.12.11 (Sincronizado em ambos)  
**Status:** ✅ Pronto para Desenvolvimento

---

## 🚀 Iniciar os Serviços

### Opção 1: Terminal Separado para Cada Serviço (Recomendado)

**Terminal 1 - Backend (porta 8000):**
```powershell
cd packages\alfa_erp_backend
. .venv\Scripts\Activate.ps1
uvicorn alfa_erp_backend.main:app --reload
```

**Terminal 2 - Admin (porta 8001):**
```powershell
cd packages\alfa_erp_backend_retaguarda_sh
. .venv\Scripts\Activate.ps1
uvicorn alfa_erp_backend_retaguarda_sh.main:app --reload
```

### Opção 2: Script de Gerenciamento

```bash
# Status dos ambientes
python scripts/manage_environments.py status

# Validar configuração
python scripts/manage_environments.py validate

# Testar importações
python scripts/manage_environments.py test

# Iniciar ambos (em novo terminal)
python scripts/manage_environments.py start
```

---

## 📚 Acessar Documentação

| Serviço | URL | Descrição |
|---------|-----|-----------|
| Backend | http://127.0.0.1:8000 | API principal (32 módulos) |
| Backend Docs | http://127.0.0.1:8000/docs | Swagger UI |
| Admin | http://127.0.0.1:8001 | API de administração |
| Admin Docs | http://127.0.0.1:8001/docs | Swagger UI Admin |

---

## 🧪 Testar APIs

### Health Check Backend
```bash
curl -X GET http://127.0.0.1:8000/health
```
**Resposta:**
```json
{"status": "healthy", "service": "alfa-erp-backend"}
```

### Health Check Admin
```bash
curl -X GET http://127.0.0.1:8001/health
```
**Resposta:**
```json
{"status": "healthy", "service": "alfa-erp-retaguarda"}
```

---

## 📁 Estrutura de Diretórios

```
c:\fenix\markitdown\
├── packages/
│   ├── alfa_erp_backend/             # 32 módulos
│   │   ├── .venv/                    # Python 3.12.11
│   │   ├── src/alfa_erp_backend/
│   │   ├── pyproject.toml            # 66 pacotes
│   │   └── README.md
│   │
│   └── alfa_erp_backend_retaguarda_sh/  # Admin
│       ├── .venv/                       # Python 3.12.11
│       ├── src/alfa_erp_backend_retaguarda_sh/
│       ├── pyproject.toml               # 39 pacotes
│       └── README.md
│
├── alfa_erp.md                       # 📖 Documentação Completa
├── scripts/
│   └── manage_environments.py        # 🔧 Gerenciador
└── docs/
    └── api_reference/               # Auto-gerado
```

---

## 🔗 Integração com MarkItDown

### Converter Documentação para Markdown

```bash
# Ativar ambiente principal
cd c:\fenix\markitdown
. .venv\Scripts\Activate.ps1

# Converter especificações em PDF/DOCX
python -c "
from markitdown import MarkItDown

md = MarkItDown(enable_plugins=True)
result = md.convert('spec.pdf')
print(result.markdown)
" > docs/especificacao.md
```

### Gerar Documentação Automática

```bash
python scripts/generate_docs.py --source packages/alfa_erp_backend/src --output docs/api
```

---

## 📊 Arquitetura Visual

### Deploy Local (Desenvolvimento)

```
┌─────────────────┐
│  Cliente Web    │
└────────┬────────┘
         │
    ┌────┴─────┐
    ↓          ↓
┌────────────┐ ┌──────────────┐
│ Backend    │ │ Admin API    │
│ :8000     │ │ :8001       │
│(32 mods)  │ │ (Retaguarda) │
└─────┬──────┘ └──────┬───────┘
      │               │
      └───────┬───────┘
              ↓
        ┌──────────────┐
        │  PostgreSQL  │
        │  Redis       │
        └──────────────┘
```

---

## 📝 Módulos Disponíveis

### Backend (32 módulos)

**Core (8):**
- auth, config, database, migrations, models, schemas, exceptions, utils

**Negócio (16):**
- vendas, compras, estoque, financeiro, rh, fiscal, producao, planejamento
- clientes, fornecedores, projetos, qualidade, manutencao, ativo_fixo, contabilidade, relatorios

**Utilitários (8):**
- logging, cache, monitoring, analytics, notifications, export, import, audit

### Admin
- Gestão de clientes (tenants)
- Administração de usuários
- Configurações globais
- Auditoria

---

## 🔐 Segurança Básica

### Variáveis de Ambiente

Criar `.env` em cada projeto:

**Backend:**
```env
DATABASE_URL=postgresql://user:password@localhost:5432/alfa_erp
REDIS_URL=redis://localhost:6379/0
JWT_SECRET_KEY=seu-secret-key-super-secreto
DEBUG=False
ENVIRONMENT=development
```

**Admin:**
```env
DATABASE_URL=postgresql://user:password@localhost:5432/alfa_erp_admin
REDIS_URL=redis://localhost:6379/1
JWT_SECRET_KEY=seu-admin-secret-key
DEBUG=False
```

---

## 🐛 Troubleshooting

### Problema: "Port already in use"

```bash
# Encontrar processo usando a porta
netstat -ano | findstr :8000

# Matar processo (Windows)
taskkill /PID <PID> /F
```

### Problema: "Module not found"

```bash
# Verificar ambiente está ativado
# Prompt deve começar com (.venv)

# Se não, ativar:
. .venv\Scripts\Activate.ps1

# Reinstalar:
uv pip install -e .
```

### Problema: Python versão errada

```bash
# Verificar versão
python --version

# Deve ser 3.12.11
# Se não, criar novo venv:
uv venv --python 3.12 .venv
```

---

## 📚 Documentação Completa

Para arquitetura detalhada, APIs, e estrutura de módulos:

👉 **Veja: [alfa_erp.md](../alfa_erp.md)**

---

## ✅ Checklist

- [x] Python 3.12.11 sincronizado
- [x] uv instalado e configurado
- [x] .venv criado para backend
- [x] .venv criado para admin
- [x] FastAPI instalado em ambos
- [x] Dependências resolvidas (66 + 39 pacotes)
- [x] Importações validadas
- [x] Health checks respondendo
- [x] Swagger docs acessível
- [x] Documentação completa gerada
- [ ] PostgreSQL configurado
- [ ] Redis configurado
- [ ] Primeira migração rodada
- [ ] Testes passando

---

## 🆘 Suporte

- 📖 Documentação: [alfa_erp.md](../alfa_erp.md)
- 🔧 Gerenciador: `python scripts/manage_environments.py --help`
- 📊 Status: `python scripts/manage_environments.py status`

---

**Pronto para começar! 🚀**
