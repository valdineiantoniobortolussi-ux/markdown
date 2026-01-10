# Alfa ERP Flask

**Versão:** 0.1.0a1 (Flask)
**Python:** 3.12.11
**Framework:** Flask 3.0.3 + Flask-SQLAlchemy

## Descrição

Implementação backend do Alfa ERP em **Flask** (compatível com ERP original). Este projeto mantém a estrutura modular do FastAPI, mas utiliza Flask como framework web.

## Instalação rápida

```bash
cd packages/alfa_erp_flask
source .venv-flask-3.12/bin/activate  # Linux/macOS
# ou no PowerShell Windows:
# . ..\..\.venv-flask-3.12\Scripts\Activate.ps1

uv pip install -e .
uv pip install -e ".[dev]"
```

## Rodar servidor

```bash
flask run --reload
```

(Padrão: `http://localhost:5000`)

## Executar testes

```bash
pytest
```

## Documentação

- [DESENVOLVIMENTO_FLASK.md](../../DESENVOLVIMENTO_FLASK.md) — Cronologia e padrões do projeto Flask
- [RELATORIO_DESEMPENHO.md](../../RELATORIO_DESEMPENHO.md) — Benchmark Flask vs FastAPI
