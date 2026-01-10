# Alfa ERP FastAPI (Otimizado)

**Versão:** 0.1.0a1 (FastAPI Optimized)
**Python:** 3.12.11
**Framework:** FastAPI 0.109+ + Uvicorn 0.27+
**Parser JSON:** orjson (alto desempenho)

## Descrição

Implementação backend do Alfa ERP em **FastAPI** com otimizações para máxima performance. Este projeto utiliza dependências de última geração e configurações otimizadas.

## Instalação rápida

```bash
cd packages/alfa_erp_fastapi_3p12_opt
source .venv-fastapi-3.12-opt/bin/activate  # Linux/macOS
# ou no PowerShell Windows:
# . ..\..\.venv-fastapi-3.12-opt\Scripts\Activate.ps1

uv pip install -e .
uv pip install -e ".[dev]"
```

## Rodar servidor

```bash
uvicorn alfa_erp_fastapi_opt.main:app --reload --host 0.0.0.0 --port 8000
```

(Padrão: `http://localhost:8000`)

## Executar testes

```bash
pytest
```

## Documentação

- [DESENVOLVIMENTO_FASTAPI_3.14.md](../../DESENVOLVIMENTO_FASTAPI_3.14.md) — Cronologia e padrões do projeto FastAPI
- [RELATORIO_DESEMPENHO.md](../../RELATORIO_DESEMPENHO.md) — Benchmark Flask vs FastAPI
