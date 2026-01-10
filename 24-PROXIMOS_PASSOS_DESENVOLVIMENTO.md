# 24 — Próximos Passos Rápidos para Desenvolvimento do ERP

Objetivo: fornecer um guia lógico, enxuto e acionável para continuar o desenvolvimento do ERP e manter excelência na documentação.

Tempo estimado para seguir o roteiro: 1–3 horas (primeiros passos)

---

## 1) Prioridade Imediata (Hoje)
- Receber o DER completo do cliente e anexar em `07-DER_TEMPLATE.md`.
- Mapear entidades principais → criar lista de modelos prioritários (Clientes, Produtos, Pedidos, Faturas, Estoque).
- Implementar 1 módulo piloto completo (Model → Schema → Service → Routes → Tests).
- Atualizar `18-GUIA_ADICIONAR_NOVO_MODULO.md` com decisões de mapeamento do DER.

Comandos úteis (PowerShell):

```powershell
# Ativar venv Flask
. .venv-flask-3.12\Scripts\Activate.ps1
cd packages\alfa_erp_flask
pytest -q

# Ativar venv FastAPI
. .venv-fastapi-3.12-opt\Scripts\Activate.ps1
cd packages\alfa_erp_fastapi_3p12_opt
pytest -q
```

---

## 2) Checklist para adicionar um novo módulo (rápido)
1. Adicionar modelo SQLAlchemy em `models/` (siga `20-MODELOS_ORM_REFERENCIA.md`).
2. Criar schemas Pydantic (Create/Update/Response).
3. Implementar service (regras de negócio reutilizáveis).
4. Adicionar rotas (Blueprint em Flask / APIRouter em FastAPI).
5. Escrever 3 testes básicos: criar, listar, obter.
6. Atualizar `19-API_ENDPOINTS_COMPLETA.md` e `23-INDICE_COMPLETO.md`.
7. Adicionar migração (Alembic) e script SQL de seed (docker-mysql/init-scripts).

---

## 3) Regras minimalistas de documentação (manter excelência)
- Nome de arquivo: `NN-DESCRITIVO.md` (ex.: `18-GUIA_ADICIONAR_NOVO_MODULO.md`).
- Cada documento começa com: data, versão, objetivo, público e tempo estimado.
- Use títulos curtos e bullet lists; inclua exemplos de comandos.
- Toda alteração no código que adiciona endpoints deve incluir atualização nos arquivos: `19-API_ENDPOINTS_COMPLETA.md` e `20-MODELOS_ORM_REFERENCIA.md`.
- Revisão: 1 revisor técnico + 1 revisor de produto antes do merge.

---

## 4) Processo Git / PR mínimo obrigatório
- Branch: `feature/<modulo>-<descrição>`
- Conteúdo do PR:
  - Descrição curta + link para DER
  - Lista de changes (model, schema, service, routes, tests)
  - Comandos para rodar localmente
  - Checklist: testes passam, migrations, docs atualizados

Exemplo de comandos para revisão:

```powershell
git checkout -b feature/produtos-criar
git push origin feature/produtos-criar
# Rodar testes
pytest -q
```

---

## 5) Automação e qualidade rápida
- Linter: `ruff` e `pre-commit` (já configurados) — rode antes do PR.
- Formatação: `python -m black .` (se aplicável).
- Verificação de links nos docs: usar `markdown-link-check` ou simples grep para `.md`.

Comandos rápidos:

```powershell
# Rodar ruff
ruff check .
# Rodar black
python -m black .
```

---

## 6) Cronograma curta (primeiras 2 semanas)
- Dia 0–2: Receber DER, mapear entidades, escolher módulo piloto.
- Dia 3–7: Implementar módulo piloto (incl. testes + docs).
- Semana 2: Implementar 2–4 módulos adicionais; criar pipeline simples de CI para testes.

---

## 7) Próximos passos para mim (o assistente)
- Atualizar links internos nos `.md` para refletir a numeração padronizada e garantir navegação (opção: executar agora).
- Executar verificação final de links e reportar inconsistências.
- Gerar um pequeno checklist automatizado para PRs e doc updates (template PR).

---

## Referências rápidas
- Guia novo módulo: [18-GUIA_ADICIONAR_NOVO_MODULO.md](18-GUIA_ADICIONAR_NOVO_MODULO.md)
- Endpoints: [19-API_ENDPOINTS_COMPLETA.md](19-API_ENDPOINTS_COMPLETA.md)
- Models: [20-MODELOS_ORM_REFERENCIA.md](20-MODELOS_ORM_REFERENCIA.md)
- Índice mestre: [23-INDICE_COMPLETO.md](23-INDICE_COMPLETO.md)
- Sumário executivo: [22-SUMARIO_EXECUTIVO.md](22-SUMARIO_EXECUTIVO.md)

---

Se concorda, eu atualizo automaticamente os links internos agora e executo uma varredura final, assim finalizamos a padronização completa. Responda "sim, atualize" para eu prosseguir ou "não, depois" para agendarmos.
