# Alfa ERP Backend - Retaguarda (Admin)

Módulo de administração geral para gerenciar clientes, usuários e configurações do Alfa ERP.

## Funcionalidades

- Gestão de clientes (empresas)
- Administração de usuários
- Controle de permissões
- Configurações globais
- Auditoria de sistemas
- Relatórios administrativos

## Início Rápido

```bash
uv venv --python 3.12 .venv
. .venv\Scripts\Activate.ps1
uv pip install -e .
uvicorn alfa_erp_backend_retaguarda_sh.main:app --reload --port 8001
```

Documentação: http://localhost:8001/docs
