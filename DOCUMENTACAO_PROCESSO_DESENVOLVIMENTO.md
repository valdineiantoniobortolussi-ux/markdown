# Documentação do Processo de Desenvolvimento — Alfa ERP

**Versão:** 0.1.0a1
**Data:** 9 de janeiro de 2026
**Idioma:** Português (pt-BR)

---

## Objetivo deste documento

Registrar, passo a passo e de forma didática, todo o processo de criação, configuração e scaffold do projeto Alfa ERP dentro deste workspace. Este material serve para análise técnica e compreensão do fluxo de trabalho adotado.

---

## Sumário executivo

- Criados dois pacotes principais: `alfa_erp_backend` (backend dos 37 módulos) e `alfa_erp_backend_retaguarda_sh` (admin/retaguarda).
- Ambiente Python padronizado em `3.12.11` com `uv` como gerenciador/instalador (virtualenv `.venv`).
- Implementado módulo completo `Clientes` (model, schemas, services, routes, testes).
- Scaffold (placeholders) criado para todos os módulos listados pelo usuário (rotas, e quando necessário models/schemas/services).
- Scripts utilitários adicionados: `scripts/manage_environments.py`, `scripts/generate_docs.py`, `scripts/check_internal_imports.py`.
- Arquivos de documentação e guias: `TUTORIAL_DESENVOLVIMENTO_ERP.md`, `COMECO_AQUI.md`, `MODULO_CLIENTES_IMPLEMENTADO.md` e outros.

---

## Ambiente de desenvolvimento

Requisitos mínimos:
- Windows (ambiente do usuário)
- Python 3.12.x (3.12.11 preferível)
- `uv` instalado globalmente (recomenda-se reinstalar se houver problemas com o binário)
- Docker (opcional para PostgreSQL/Redis)

Ativação do ambiente (PowerShell):

```powershell
cd c:\fenix\markitdown\packages\alfa_erp_backend
. .venv\Scripts\Activate.ps1
```

Instalar dependências (com `uv` no `.venv`):

```powershell
uv pip install -e .
```

Observação: preferimos `uv pip install` conforme configuração do projeto para resolução rápida de pacotes.

---

## Lista oficial de módulos (fornecida pelo usuário)

1. Administrativo
2. AFV
3. Agenda
4. BI
5. BP-e
6. Cadastros
7. Comissões
8. Compras
9. Contabilidade
10. Contratos
11. CRM
12. CT-e
13. eSocial
14. Estoque
15. Etiquetas
16. Financeiro
17. Fiscal
18. Folha
19. Frotas
20. GED
21. Gerador de Arquivos
  - 21.1 SPED Fiscal
  - 21.2 SPED Contábil
  - 21.3 SPED Contribuições
  - 21.4 REINF
  - 21.5 Sintegra
  - 21.6 eSocial
22. Gôndolas
23. Inventário
24. Loja virtual
25. MDF-e
26. NFe
27. NFS-e
28. Orçamentos
29. OS (Ordem de Serviço)
30. Patrimônio
31. PCP
32. Ponto
33. Projetos
34. SPED (genérico)
35. Tributação
36. Vendas
37. WMS

---

## Cronologia das ações realizadas (resumo passo a passo)

1. Inicialização do workspace e análise do projeto `markitdown` existente.
2. Padronização dos ambientes Python (`.venv`) para Python 3.12.11 usando `uv`.
3. Criação dos dois pacotes Alfa ERP: `alfa_erp_backend` e `alfa_erp_backend_retaguarda_sh`.
4. Resolução de conflito de dependência (`psycopg` ajustado para compatibilidade).
5. Implementação completa do módulo `Clientes` com:
   - Model SQLAlchemy
   - Schemas Pydantic (Create / Update / Response)
   - Serviço de negócio (`ClienteService`)
   - Rotas REST (`/api/v1/clientes`)
   - Testes de integração com `pytest` (arquivo `tests/test_clientes_api.py`)
6. Criação de scaffolds (placeholders) para todos os módulos listados (rotas, e onde aplicável models/schemas/services).
7. Adição de scripts de suporte: gerenciamento de ambientes, geração de documentação, checagem de imports.
8. Ajustes de configuração do editor (ex.: `pyrightconfig.json`, `pyproject.toml` com regras ruff/isort) para reduzir ruídos no IDE.

---

## Padrão de implementação adotado (por módulo)

Para manter uniformidade, cada módulo segue o mesmo padrão:

- `models/<modulo>.py` — definição das tabelas via SQLAlchemy `Base`.
- `schemas/<modulo>.py` — `pydantic` `BaseModel` para validação (Create/Update/Response).
- `services/<modulo>_service.py` — classe com métodos estáticos: `criar`, `obter`, `listar`, `atualizar`, `deletar` (quando aplicável).
- `routes/<modulo>.py` — `APIRouter(prefix="/api/v1/<slug>")` com endpoints REST; durante scaffolding, cada rota tem `GET /` placeholder.

Este padrão facilita testes automáticos, geração de documentação e padronização para o frontend.

---

## Exemplo de fluxo para criar um módulo (tutorial rápido)

1. Criar model em `src/alfa_erp_backend/models/<modulo>.py`.
2. Criar schema em `src/alfa_erp_backend/schemas/<modulo>.py`.
3. Criar service em `src/alfa_erp_backend/services/<modulo>_service.py`.
4. Criar rota placeholder em `src/alfa_erp_backend/routes/<modulo>.py`.
5. (Opcional) Adicionar testes `tests/test_<modulo>_api.py`.
6. (Após validação) registrar router em `main.py` via `app.include_router(...)` (não feito automaticamente neste projeto para evitar regressões no frontend).

---

## Principais arquivos criados/alterados

- `packages/alfa_erp_backend/src/alfa_erp_backend/main.py` — app FastAPI (mantido sem mudanças que afetem o frontend)
- `packages/alfa_erp_backend/src/alfa_erp_backend/models/` — models criados (ex.: `clientes.py`, `vendas.py`, `nfe.py`, `nfse.py`, `gondolas.py`, `inventario.py`, `mdfe.py`, `patrimonio.py`)
- `packages/alfa_erp_backend/src/alfa_erp_backend/schemas/` — schemas correspondentes
- `packages/alfa_erp_backend/src/alfa_erp_backend/services/` — serviços (clientes, vendas, nfe, nfse, gondolas, inventario)
- `packages/alfa_erp_backend/src/alfa_erp_backend/routes/` — rotas placeholders para todos os módulos
- `packages/alfa_erp_backend/tests/test_clientes_api.py` — suíte de testes do módulo `Clientes`
- `scripts/manage_environments.py` — automação de ambientes
- `scripts/generate_docs.py` — geração automática de documentação
- `scripts/check_internal_imports.py` — checagem de imports internos
- Arquivos de documentação: `DOCUMENTACAO_PROCESSO_DESENVOLVIMENTO.md`, `TUTORIAL_DESENVOLVIMENTO_ERP.md`, `MODULO_CLIENTES_IMPLEMENTADO.md`, `COMECO_AQUI.md`, `alfa_erp.md`

---

## Como rodar os testes (exemplo de `Clientes`)

```powershell
cd c:\fenix\markitdown\packages\alfa_erp_backend
. .venv\Scripts\Activate.ps1
python -m pytest tests/test_clientes_api.py -v
```

Se não tiver `pytest` instalado no `.venv`, instale via `uv pip install pytest`.

---

## Checagem rápida de imports internos

Para validar sintaxe e imports que não necessitam de FastAPI no runtime, use:

```powershell
cd c:\fenix\markitdown
. .venv\Scripts\Activate.ps1
python scripts/check_internal_imports.py
```

Esse script tenta importar os módulos `models`, `schemas` e `services` criados e reporta falhas de importação (sintaxe/erros de dependência local).

---

## Convenções de código e normas adotadas

- Tipagem explícita sempre que possível (type hints)
- Nomes em inglês misturado com pt-BR (mantido conforme histórico do projeto)
- Padrão REST com prefixo `/api/v1/` para todos os módulos
- Pydantic v2 para schemas
- SQLAlchemy ORM (declarative base)
- Validações básicas via Pydantic e exceptions customizadas
- Testes com `pytest` e `TestClient` do FastAPI

---

## Erros comuns & soluções rápidas

- Pylance/Pyright mostrando "reportMissingImports": garantir que o `.venv` correto esteja ativado no VS Code e que `pyrightconfig.json` aponte para os roots.
- Erro ao iniciar `uvicorn`: verificar se `main.py` não foi alterado de forma a importar módulos não existentes; usar `python -c "from alfa_erp_backend import app"` para conferir.
- Portas ocupadas: verificar via `netstat -ano | findstr :8000` e finalizar processo com `taskkill /PID <pid> /F`.

---

## Checklist de entrega (para revisão acadêmica/técnica)

- [x] Ambiente Python sincronizado
- [x] Dois pacotes (backend + admin) criados
- [x] Módulo `Clientes` implementado com testes
- [x] Scaffolds para os 37 módulos criados (routes + modelos/schemas/services quando aplicável)
- [x] Scripts de suporte adicionados
- [x] Documentação básica e tutoriais incluídos
- [ ] Implementação completa de todos os módulos (pendente)
- [ ] Migrações Alembic / Banco de produção configurado (pendente)
- [ ] Autenticação completa com JWT integrada em todos os endpoints (pendente)

---

## Próximos passos recomendados

1. Implementar em profundidade os módulos prioritários (ex.: `Cadastros`, `Vendas`, `Compras`).
2. Adicionar migrações com Alembic e scripts de seed (dados de exemplo).
3. Configurar CI (GitHub Actions) com testes, linting e geração automática de documentação.
4. Implementar autenticação JWT e RBAC com integração ao módulo `auth`.
5. Dockerizar serviços e rodar ambiente completo via `docker-compose` (Postgres + Redis + Backend + Admin).

---

## Contato do desenvolvedor responsável

- Autor: Equipe Alfa ERP (projeto interno)
- Repositório local: `c:\fenix\markitdown`

---

Se desejar, posso:
- Gerar um Sumário Executivo em PDF (via `pandoc`)
- Gerar a tabela completa de arquivos criados com links para os caminhos no workspace
- Continuar implementando módulos prioritários

