# 26 - GitHub: Criação detalhada (passo-a-passo) e verificação

Este guia documenta, em detalhes, cada comando e ação necessários para:
- instalar/autorizar o GH CLI;
- criar o repositório remoto privado `markitdown` no GitHub;
- empurrar (push) o código local para o remoto;
- configurar secrets e proteção de branch;
- verificar o CI (GitHub Actions) e baixar o `CHECKLIST.md` gerado.

OBS: Alguns comandos exigem que você execute localmente (não posso executar `gh auth login` aqui). Forneço instruções para PowerShell (Windows) e Bash (WSL/macOS/Linux).

Índice:
- A. Instalar GH CLI
- B. Autenticar GH CLI
- C. Confirmar estado do repositório local
- D. Criar repositório remoto privado `markitdown` e push
- E. Verificar CI (execução do workflow)
- F. Baixar e integrar `CHECKLIST.md` gerado pelo CI
- G. Adicionar secrets via GH CLI
- H. Proteger `main` e boas práticas
- I. Troubleshooting comum

---

A. Instalar GH CLI

1) Windows (Winget) — abra PowerShell como Administrador e execute:

```powershell
winget install --id GitHub.cli -e
```

O que faz: instala o cliente oficial `gh` do repositório Microsoft/winget.
Saída esperada: mensagens do instalador; no final `Successfully installed`.

2) Windows (Chocolatey) — se usa `choco`:

```powershell
choco install gh -y
```

3) WSL / Ubuntu (exemplo) — rode em uma shell bash dentro do WSL:

```bash
curl -fsSL https://cli.github.com/packages/githubcli-archive-keyring.gpg | sudo dd of=/usr/share/keyrings/githubcli-archive-keyring.gpg
sudo chmod go+r /usr/share/keyrings/githubcli-archive-keyring.gpg
echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/githubcli-archive-keyring.gpg] https://cli.github.com/packages stable main" | sudo tee /etc/apt/sources.list.d/github-cli.list > /dev/null
sudo apt update
sudo apt install gh -y
```

Verificação (após instalar):

```bash
gh --version
```

Deve exibir algo como `gh version X.Y.Z`.

---

B. Autenticar GH CLI

1) Execute:

```bash
gh auth login
```

2) Escolha as opções interativas:
- Host: `GitHub.com`
- Protocol: `HTTPS`
- Auth method: `Login with a web browser` (recomendado) ou `Paste an authentication token` (usando PAT)

3) Ao finalizar, verifique status:

```bash
gh auth status
```

Saída esperada: deve mostrar sua conta conectada e escopos.

---

C. Confirmar estado do repositório local

Na raiz do projeto (onde está este guia), verifique:

```bash
git status
git branch --show-current
git log -1 --pretty=oneline
```

O que esses comandos fazem:
- `git status`: mostra arquivos não commitados.
- `git branch --show-current`: confirma que você está na branch `main`.
- `git log -1`: confirma o último commit (mensagem e hash).

Se o repositório ainda não estiver inicializado, rode:

```bash
git init
git add .
git commit -m "chore: inicial commit + CI workflow + scripts"
git branch -M main
```

---

D. Criar repositório remoto privado `markitdown` e push

Opção 1 — usar o script PowerShell (Windows):

```powershell
.\scripts\create_github_repo.ps1 -Name markitdown -Visibility private
```

O que o script faz (resumo): chama `gh repo create markitdown --private --source . --remote origin --push`.

Opção 2 — usar o script Bash (WSL/macOS/Linux):

```bash
./scripts/create_github_repo.sh markitdown private
```

Opção 3 — comando direto `gh`:

```bash
gh repo create markitdown --private --source . --remote origin --push
```

Explicação passo-a-passo do comando direto:
- `gh repo create markitdown` → cria um novo repositório com o nome `markitdown` na sua conta (por padrão, usuário atual do GH CLI).
- `--private` → cria o repositório como privado.
- `--source .` → usa o diretório atual como fonte para inicializar o repositório remoto (adiciona arquivos do diretório ao repo remoto).
- `--remote origin` → adiciona o remote `origin` ao git local apontando para o repo criado.
- `--push` → faz `git push -u origin main` automaticamente.

Saída esperada:
- Mensagens de criação do repositório e URL remoto; no final `Pushed branch main to origin`.

Se preferir criar o repositório em uma organização específica:

```bash
gh repo create ORG_NAME/markitdown --private --source . --remote origin --push
```

---

E. Verificar CI (execução do workflow)

1) Listar runs recentes:

```bash
gh run list --repo YOUR_USER_OR_ORG/markitdown --limit 5
```

2) Ver a saída do último run (logs):

```bash
gh run view <run-id> --repo YOUR_USER_OR_ORG/markitdown --log
```

3) Pelo web: acessar `https://github.com/YOUR_USER_OR_ORG/markitdown/actions` e abrir o job `test-and-checklist`.

Observação: o workflow criado (`.github/workflows/ci.yml`) dispara em push para `main` — após o `gh repo create` com `--push` o workflow deve rodar automaticamente.

---

F. Baixar e integrar `CHECKLIST.md` gerado pelo CI

Usar os scripts incluídos para baixar artifact `checklist` e substituir local `CHECKLIST.md`:

Bash:
```bash
./scripts/validate_github_workflows.sh
```

PowerShell:
```powershell
.\scripts\validate_github_workflows.ps1
```

O que fazem:
- detectam `origin` remoto e extraem `owner/repo`;
- usam `gh run list` para obter a última execução;
- baixam o artifact nomeado `checklist` (se existir) e copiam `CHECKLIST.md` localmente.

Após rodar, abra `CHECKLIST.md` e confirme que a seção `## 1. Documentação numerada (existência)` e `## 3. Infraestrutura Docker / MySQL` refletem o estado atual.

---

G. Adicionar secrets via GH CLI (exemplo)

```bash
gh secret set DB_PASSWORD --body 'SenhaSuperSegura' --repo YOUR_USER_OR_ORG/markitdown
```

Explicação: `gh secret set NAME --body 'value' --repo owner/repo` adiciona o segredo ao repositório para uso em workflows.

Ver secrets:

```bash
gh secret list --repo YOUR_USER_OR_ORG/markitdown
```

---

H. Proteger `main` (via UI ou gh)

Via interface web:
1. Vá em `Settings` → `Branches` → `Branch protection rules` → `Add rule`.
2. Em `Branch name pattern` escreva `main`.
3. Marque `Require status checks to pass before merging` e selecione `test-and-checklist`.
4. Marque `Require pull request reviews before merging` e defina número mínimo de revisores.

Via `gh` (exemplo simples — pode requerer permissões de admin):

```bash
gh api -X PUT repos/YOUR_USER_OR_ORG/markitdown/branches/main/protection -f required_status_checks='{"strict":true,"contexts":["test-and-checklist"]}' -f enforce_admins=true
```

Nota: a API direta exige payload JSON mais completo; usar UI é mais simples.

---

I. Troubleshooting comum

- Erro: `gh: not found` → instale `gh` e reinicie o terminal.
- Erro: `not authenticated` → execute `gh auth login` e confirme com `gh auth status`.
- Erro: `repository already exists` → escolha outro nome ou remova remote local e use `gh repo fork`/`clone` correto.
- Workflow não inicia após push → confirme se o workflow tem `on: push` e se o push foi no branch configurado (`main`). Verifique logs em `Actions`.

---

Comandos rápidos (resumo)

- Instalar (WSL): veja seção A.
- Autenticar: `gh auth login`
- Criar repo privado + push: `gh repo create markitdown --private --source . --remote origin --push`
- Ver runs: `gh run list --repo YOUR_USER_OR_ORG/markitdown`
- Baixar checklist: `./scripts/validate_github_workflows.sh`

---

Se quiser, eu posso:
- gerar um script adicional que preenche `YOUR_USER_OR_ORG` automaticamente (se você me disser seu usuário/organização), e/ou
- executar validações remotas se você me autorizar a usar um PAT aqui (não recomendado em chat público).
