# Alfa ERP Backend

Sistema modular de gestão empresarial com 32 módulos escaláveis.

## Estrutura de Módulos

```
Módulos Core (8)         | Módulos de Negócio (16)      | Módulos Utilitários (8)
├─ auth                  | ├─ vendas                    | ├─ logging
├─ config                | ├─ compras                   | ├─ cache
├─ database              | ├─ estoque                   | ├─ monitoring
├─ migrations            | ├─ financeiro                | ├─ analytics
├─ models               | ├─ rh                        | ├─ notifications
├─ schemas              | ├─ fiscal                    | ├─ export
├─ exceptions           | ├─ producao                  | ├─ import
└─ utils                | ├─ planejamento              | └─ audit
                        | ├─ clientes
                        | ├─ fornecedores
                        | ├─ projetos
                        | ├─ qualidade
                        | ├─ manutencao
                        | ├─ ativo_fixo
                        | ├─ contabilidade
                        | └─ relatorios
```

## Início Rápido

```bash
# Criar ambiente
uv venv --python 3.12 .venv

# Ativar
. .venv\Scripts\Activate.ps1

# Instalar
uv pip install -e .

# Rodar
uvicorn alfa_erp_backend.main:app --reload
```

## APIs

Cada módulo expõe APIs REST independentes:

- `POST /api/v1/{modulo}/create`
- `GET /api/v1/{modulo}/{id}`
- `PUT /api/v1/{modulo}/{id}`
- `DELETE /api/v1/{modulo}/{id}`

Documentação interativa: http://localhost:8000/docs
