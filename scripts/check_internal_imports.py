"""
Checa importação de módulos internos do Alfa ERP sem depender de pacotes externos.
Roda import para models, schemas e services que não importem FastAPI diretamente.
"""

import importlib
import sys

modules = [
    "alfa_erp_backend.models.clientes",
    "alfa_erp_backend.services.clientes_service",
    "alfa_erp_backend.schemas.clientes",
    "alfa_erp_backend.models.vendas",
    "alfa_erp_backend.services.vendas_service",
    "alfa_erp_backend.schemas.vendas",
    "alfa_erp_backend.models.nfe",
    "alfa_erp_backend.services.nfe_service",
    "alfa_erp_backend.schemas.nfe",
    "alfa_erp_backend.models.nfse",
    "alfa_erp_backend.services.nfse_service",
    "alfa_erp_backend.schemas.nfse",
    "alfa_erp_backend.models.gondolas",
    "alfa_erp_backend.services.gondolas_service",
    "alfa_erp_backend.schemas.gondolas",
    "alfa_erp_backend.models.inventario",
    "alfa_erp_backend.services.inventario_service",
    "alfa_erp_backend.schemas.inventario",
    "alfa_erp_backend.models.mdfe",
    "alfa_erp_backend.models.patrimonio",
]

failures = []

for mod in modules:
    try:
        importlib.import_module(mod)
        print(f"OK: {mod}")
    except Exception as e:
        failures.append((mod, repr(e)))
        print(f"FAIL: {mod} -> {e}")

if failures:
    print("\nSummary of failures:")
    for mod, err in failures:
        print(mod, err)
    sys.exit(1)
else:
    print("\nAll internal imports loaded successfully.")
    sys.exit(0)
