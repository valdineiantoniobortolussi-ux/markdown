# 25 - GitHub: Criação, CI e Operações (Documentação Completa)

Este documento descreve, em PT-BR, todos os passos necessários para criar o repositório remoto no GitHub, configurar CI (GitHub Actions), publicar o repositório local, adicionar segredos, proteger branches e verificar que o `CHECKLIST.md` e os workflows geram artefatos.

## 1. Pré-requisitos
- Conta no GitHub.
- GH CLI instalado e autenticado (recomendado): `gh auth login`.
- Acesso à internet e permissões para criar repositórios na conta/organização alvo.
- (Opcional) PAT (Personal Access Token) se preferir usar `curl`/API — NÃO cole o token em chats públicos.

## 2. Arquivos já adicionados neste repositório
- Workflow CI: `.github/workflows/ci.yml` — roda `pytest`, gera `CHECKLIST.md` e publica como artifact.
- Script criação repo (PowerShell): `scripts/create_github_repo.ps1` (usa `gh repo create`).
- Script criação repo (Bash): `scripts/create_github_repo.sh` (usa `gh repo create`).

## 3. Autenticar GH CLI (recomendado)
Abra um terminal e execute:

PowerShell / Windows:

```powershell
gh auth login
```

Linux / WSL / macOS:

```bash
gh auth login
```

Siga o assistente. Após autenticar, `gh` poderá criar repositórios e empurrar commits.

## 4. Comando rápido para criar o repositório remoto e dar push (recomendado)
Escolha um nome para o repo (ex.: `markitdown`). Execute um dos comandos abaixo a partir da raiz do projeto.

PowerShell (Windows):

```powershell
.\scripts\create_github_repo.ps1 -Name markitdown -Visibility public
```

Bash (WSL/macOS/Linux):

```bash
./scripts/create_github_repo.sh markitdown public
```

O script usa `gh repo create <name> --source . --remote origin --push` — cria o repo e faz push do branch `main`.

Se preferir o comando direto sem script:

```bash
gh repo create markitdown --public --source . --remote origin --push
```

Observação: se já existe um repositório remoto com o mesmo nome, o comando falhará; escolha um nome único.

## 5. Alternativa: criar repositório via API (usar somente se souber usar PAT)
Exemplo (não cole o token em chat público):

```bash
curl -H "Authorization: token $PAT" \
  -d '{"name":"markitdown","private":false}' \
  https://api.github.com/user/repos
```

Após criar, adicione `origin` e dê push:

```bash
git remote add origin https://github.com/SEU_USUARIO/markitdown.git
git push -u origin main
```

## 6. Secrets e variáveis (GitHub Actions)
- Para chaves/senhas sensíveis (ex.: DB_PASSWORD, DEPLOY_KEY, secrets para produção) use `Settings → Secrets and variables → Actions` no repositório.
- O workflow já usa o `GITHUB_TOKEN` automático para operações internas; para publicar releases ou acessar APIs externas, adicione secrets com nomes claros.

## 7. Branch protection e revisão de PRs
Recomenda-se proteger `main` com regras:
- Exigir pull requests (PRs) para merges.
- Exigir checks passados (rodar `CI` antes de permitir merge).
- Ativar revisão de código (1 ou 2 reviewers).

Configurar em: `Settings → Branches → Branch protection rules`.

## 8. Badges úteis (README)
Adicione no `README.md` o badge do workflow para indicar status de build:

```md
[![CI](https://github.com/SEU_USUARIO/markitdown/actions/workflows/ci.yml/badge.svg)](https://github.com/SEU_USUARIO/markitdown/actions/workflows/ci.yml)
```

Substitua `SEU_USUARIO` e `markitdown` conforme necessário.

## 9. Como o CI atual funciona
- Arquivo: `.github/workflows/ci.yml`.
- O job `test-and-checklist` executa:
  - `checkout`
  - `setup-python` 3.12
  - `pip install -r requirements.txt` (se existir)
  - `python -m pytest -q`
  - `python scripts/generate_checklist.py` (gera `CHECKLIST.md`)
  - publica `CHECKLIST.md` como artifact

Verifique execuções em: `Actions` no GitHub.

## 10. Verificar artefatos e logs
Ao abrir uma execução de workflow, você pode baixar o `CHECKLIST.md` gerado (artifact) ou ver logs passo-a-passo.

## 11. Integração local / executar antes de push
Para validar localmente antes de push:

```bash
python -m pytest -q
python scripts/generate_checklist.py
```

Observação: `generate_checklist.py` já foi adicionado e gera `CHECKLIST.md` automático.

## 12. Rotina recomendada após criar o repo remoto
1. Criar PRs para mudanças significativas.
2. Monitorar `Actions` para erros e artifacts.
3. Atualizar `CHECKLIST.md` (automático via CI) e marcar testes manuais como passados, se necessário.

## 13. Segurança e boas práticas
- Nunca comitar credenciais nos arquivos.
- Use secrets do GitHub Actions.
- Proteja `main` e exija revisão antes do merge.

## 14. Problemas comuns e soluções rápidas
- Erro `gh: not authenticated` → executar `gh auth login`.
- Erro `repo already exists` → escolha outro nome ou faça fork.
- Workflow falha em `pytest` → abrir logs, rodar `pytest` localmente e analisar.

## 15. Como eu posso ajudar agora
- Posso fornecer o comando exato para executar (PowerShell/Bash) com o nome de repositório que você escolher.
- Posso criar um template de `ISSUE`, `PULL_REQUEST_TEMPLATE.md` e `CONTRIBUTING.md` — quer que eu adicione esses arquivos?

---
Arquivo gerado automaticamente pelo assistente de desenvolvimento. Use os scripts em `scripts/` para criar o repositório remoto com segurança via `gh`.
