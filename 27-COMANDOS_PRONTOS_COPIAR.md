# 27 - Comandos prontos para copiar/colar (usuário: valdineiantoniobortolussi-ux)

Use este arquivo para copiar e colar comandos prontos. Seu usuário/organização é: **valdineiantoniobortolussi-ux**

## ✅ STATUS ATUAL

- **Repositório:** https://github.com/valdineiantoniobortolussi-ux/markdown
- **Status:** ✅ Repositório com banco de dados ERP COMPLETO!
- **Data do último push:** 10 de janeiro de 2026
- **Última commit:** Implementar banco de dados ERP completo (2072 linhas adicionadas)
- **Branch principal:** main (rastreando origin/main)

### 🎯 BANCO DE DADOS ERP IMPLEMENTADO:
✅ **17 Tabelas** - Clientes, Vendas, Estoque, Compras, Fiscal (NFe, NFSe, CTe, MDFe)  
✅ **15 Models Flask** - SQLAlchemy ORM completo  
✅ **15 Models FastAPI** - SQLAlchemy puro, pronto para async  
✅ **50+ Registros Seed** - Dados realistas para testes  
✅ **4 Views SQL** - Relatórios de vendas, estoque, crédito, faturamento  
✅ **Documentação:** [BANCO_DADOS_COMPLETO.md](BANCO_DADOS_COMPLETO.md)  

## 1. Verificar autenticação GH CLI

```bash
gh auth status
```

Esperado: deve exibir sua conta conectada.

---

## 2. Criar repositório privado `markitdown` e fazer push

Use o script (recomendado — PowerShell):

```powershell
.\scripts\create_github_repo.ps1 -Name markitdown -Visibility private
```

Ou script Bash:

```bash
./scripts/create_github_repo.sh markitdown private
```

Ou comando direto `gh`:

```bash
gh repo create markitdown --private --source . --remote origin --push
```

---

## 3. Listar runs do CI (workflow)

```bash
gh run list --repo valdineiantoniobortolussi-ux/markitdown --limit 5
```

Esperado: lista de execuções do workflow (se houver).

---

## 4. Ver logs da última execução do workflow

```bash
gh run view <run-id> --repo valdineiantoniobortolussi-ux/markitdown --log
```

Substitua `<run-id>` pelo ID obtido no passo 3.

---

## 5. Baixar artifact `checklist` e atualizar local

Bash:

```bash
./scripts/validate_github_workflows.sh
```

PowerShell:

```powershell
.\scripts\validate_github_workflows.ps1
```

Esperado: cria `CHECKLIST.md` atualizado com dados do CI.

---

## 6. Adicionar secret (exemplo: DB_PASSWORD)

```bash
gh secret set DB_PASSWORD --body 'SuaSenhaAqui' --repo valdineiantoniobortolussi-ux/markitdown
```

Troque `SuaSenhaAqui` pela senha real (não aparecerá em logs após criado).

---

## 7. Listar secrets existentes

```bash
gh secret list --repo valdineiantoniobortolussi-ux/markitdown
```

---

## 8. Ver repositório na web

Abra no navegador:

```
https://github.com/valdineiantoniobortolussi-ux/markitdown
```

---

## 9. Ver ações/workflows na web

```
https://github.com/valdineiantoniobortolussi-ux/markitdown/actions
```

---

## 10. Clonar o repositório em outra máquina (para referência)

```bash
gh repo clone valdineiantoniobortolussi-ux/markitdown
```

Ou via HTTPS:

```bash
git clone https://github.com/valdineiantoniobortolussi-ux/markitdown.git
```

---

## Resumo da sequência recomendada

1. Execute `gh auth status` (verifique se está autenticado)
2. Execute `.\scripts\create_github_repo.ps1 -Name markitdown -Visibility private` ou equivalente
3. Aguarde ~30 segundos para o workflow rodar
4. Execute `gh run list --repo valdineiantoniobortolussi-ux/markitdown --limit 1`
5. Execute `.\scripts\validate_github_workflows.ps1` ou Bash equivalente
6. Abra `https://github.com/valdineiantoniobortolussi-ux/markitdown/actions` para confirmar
7. Abra `CHECKLIST.md` local e verifique atualização

Pronto! Seu repositório está configurado com CI automático. 🚀
