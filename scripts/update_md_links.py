import os
import re

# Mapeamento: arquivo original -> novo atalho numerado
REPLACEMENTS = {
    'COMECE_AQUI.md': '01-COMECE_AQUI.md',
    'PASSO_A_PASSO_VISUAL.md': '02-ROTEIRO_VISUAL.md',
    'INDICE_DOCUMENTACAO_COMPLETA.md': '03-INDICE_DOCUMENTACAO.md',
    'INSTALACAO_WSL_DOCKER.md': '04-INSTALACAO_DOCKER_WSL.md',
    'INSTALACAO_DOCKER_WSL_UBUNTU.md': '04-INSTALACAO_DOCKER_WSL.md',
    'DOCKER_SETUP_RESUMIDO.md': '05-DOCKER_QUICKSTART.md',
    'DOCKER_MYSQL_QUICKSTART.md': '05-DOCKER_QUICKSTART.md',
    'TEMPLATE_GERACAO_SCHEMA_SQL.md': '07-DER_TEMPLATE.md',
    'DOCUMENTO_ARQUIVOS_ALFA_ERP.md': '08-ESTRUTURA_PASTAS.md',
    'RESUMO_ESTRUTURA_CRIADA.md': '08-ESTRUTURA_PASTAS.md',
    'DEVELOPMENT_GUIDE.md': '09-PADROES_CODIFICACAO.md',
    'SETUP.md': '10-SETUP_AMBIENTE.md',
    'DESENVOLVIMENTO_FLASK.md': '11-FLASK_ARQUITETURA_PADRAO.md',
    'DESENVOLVIMENTO_FASTAPI_3.12.md': '13-FASTAPI_ARQUITETURA_PADRAO.md',
    'RELATORIO_FINAL_FASE_1.md': '15-TESTES_E_VALIDACAO.md',
    'RELATORIO_TESTES.md': '15-TESTES_E_VALIDACAO.md',
    'DOCKER_MYSQL_QUICKSTART.md': '05-DOCKER_QUICKSTART.md',
    'ALFA_ERP_QUICK_START.md': 'ALFA_ERP_QUICK_START.md',
}

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))

md_files = []
for dirpath, dirnames, filenames in os.walk(ROOT):
    # skip virtualenvs and .git
    if '.venv' in dirpath or 'venv' in dirpath:
        continue
    for fn in filenames:
        if fn.lower().endswith('.md'):
            md_files.append(os.path.join(dirpath, fn))

print(f"Found {len(md_files)} markdown files to check")

pattern_cache = {}

changes = 0
for path in md_files:
    with open(path, 'r', encoding='utf-8') as f:
        text = f.read()

    original = text
    for old, new in REPLACEMENTS.items():
        # Replace links like ](old) or ](./old) or ](../old)
        # We'll replace any occurrence of '(' + optional path + old + ')' where inside parentheses contains old
        # Simpler: replace all occurrences of old inside parentheses
        # Build regex to find '(' + any chars + old + any chars + ')'
        # But to be safe, replace exact filename occurrences anywhere
        if old not in pattern_cache:
            pattern_cache[old] = re.compile(re.escape(old))
        text = pattern_cache[old].sub(new, text)

    if text != original:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(text)
        changes += 1
        print(f"Updated: {path}")

print(f"Done. Files modified: {changes}")
