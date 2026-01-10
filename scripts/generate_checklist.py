import os
import re
import datetime


ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))


def find_numbered_docs(root):
    docs = []
    for fn in os.listdir(root):
        if re.match(r"^\d{2}-.*\.md$", fn):
            docs.append(fn)
    docs.sort()
    return docs


def check_file(path):
    return os.path.exists(os.path.join(ROOT, path))


def find_packages(root):
    pkgs = []
    p = os.path.join(root, 'packages')
    if not os.path.isdir(p):
        return pkgs
    for name in os.listdir(p):
        pkg_dir = os.path.join(p, name)
        if os.path.isdir(pkg_dir):
            pyproject = os.path.join(pkg_dir, 'pyproject.toml')
            src = os.path.join(pkg_dir, 'src')
            pkgs.append({
                'name': name,
                'pyproject': os.path.exists(pyproject),
                'src': os.path.exists(src),
            })
    return pkgs


def find_docker_infra(root):
    items = {}
    items['Dockerfile'] = os.path.exists(os.path.join(root, 'Dockerfile'))
    items['docker-compose.yml'] = os.path.exists(os.path.join(root, 'docker-compose.yml'))
    # look for mysql init scripts
    mysql_init = False
    for dirpath, dirnames, filenames in os.walk(root):
        if any(fn.lower().endswith('.sql') for fn in filenames) and 'mysql' in dirpath.lower():
            mysql_init = True
            break
    items['mysql_init_scripts_found'] = mysql_init
    return items


def find_tests(root):
    tests = []
    for dirpath, dirnames, filenames in os.walk(root):
        for fn in filenames:
            if fn.startswith('test_') and fn.endswith('.py'):
                rel = os.path.relpath(os.path.join(dirpath, fn), root)
                tests.append(rel)
    return sorted(tests)


def write_checklist(out_path):
    docs = find_numbered_docs(ROOT)
    pkgs = find_packages(ROOT)
    docker = find_docker_infra(ROOT)
    tests = find_tests(ROOT)

    now = datetime.datetime.utcnow().replace(microsecond=0).isoformat() + 'Z'

    lines = []
    lines.append('# CHECKLIST DE CORRESPONDÊNCIA DESENVOLVIMENTO ↔ DOCUMENTAÇÃO')
    lines.append(f'- Gerado: {now} (UTC)')
    lines.append('')

    lines.append('## 1. Documentação numerada (existência)')
    if docs:
        for d in docs:
            lines.append(f'- [x] {d}')
    else:
        lines.append('- [ ] Nenhum documento numerado encontrado')
    lines.append('')

    lines.append('## 2. Pacotes / Projetos')
    if pkgs:
        for p in pkgs:
            flags = []
            flags.append('pyproject' if p['pyproject'] else 'no-pyproject')
            flags.append('src' if p['src'] else 'no-src')
            lines.append(f"- [x] {p['name']} ({', '.join(flags)})")
    else:
        lines.append('- [ ] Nenhum pacote encontrado em `packages/`')
    lines.append('')

    lines.append('## 3. Infraestrutura Docker / MySQL')
    lines.append(f"- [ {'x' if docker.get('Dockerfile') else ' '} ] Dockerfile")
    lines.append(f"- [ {'x' if docker.get('docker-compose.yml') else ' '} ] docker-compose.yml")
    lines.append(f"- [ {'x' if docker.get('mysql_init_scripts_found') else ' '} ] scripts/init SQL para MySQL encontrados")
    lines.append('')

    lines.append('## 4. Testes (arquivos encontrados)')
    if tests:
        for t in tests:
            lines.append(f'- [ ] {t}')
        lines.append('\n> Observação: marque como `[x]` após rodar `pytest` e confirmar que os testes relevantes passam.')
    else:
        lines.append('- [ ] Nenhum arquivo de teste encontrado')
    lines.append('')

    lines.append('## 5. Scripts auxiliares importantes')
    lines.append(f"- [ {'x' if os.path.exists(os.path.join(ROOT,'scripts','update_md_links.py')) else ' '} ] scripts/update_md_links.py")
    lines.append(f"- [ {'x' if os.path.exists(os.path.join(ROOT,'scripts','generate_checklist.py')) else ' '} ] scripts/generate_checklist.py")
    lines.append('')

    lines.append('## 6. Ações recomendadas')
    lines.append('- Rodar `python -m pytest -q` e marcar os testes como OK nesta checklist se passarem.')
    lines.append('- Validar navegação dos documentos numerados e atualizar links internos restantes.')
    lines.append('- Integrar execução deste script no CI (opcional).')

    with open(out_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))


if __name__ == '__main__':
    out = os.path.join(ROOT, 'CHECKLIST.md')
    write_checklist(out)
    print(f'CHECKLIST gerado em: {out}')
