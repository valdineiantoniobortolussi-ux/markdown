# 🎬 PASSO-A-PASSO VISUAL — Instalar Docker + MySQL

**Data:** 10 de janeiro de 2026

---

## 📍 Você está aqui:

```
✅ Ubuntu instalado no WSL
⏳ Docker NÃO instalado ainda
⏳ MySQL NÃO rodando ainda
```

---

## 🎯 O que você vai fazer:

```
1. Abrir Windows Terminal
2. Conectar ao WSL Ubuntu
3. Executar um script (1 comando)
4. Aguardar 5-10 minutos
5. MySQL rodando ✅
```

---

## 📺 PASSO 1: Abra Windows Terminal

### Opção A: Clique
- Clique no ícone **Windows** 
- Procure por **Terminal**
- Abra **Windows Terminal**

### Opção B: Atalho
Pressione: `Win + X`
Clique em: **Windows Terminal**

### Opção C: Tecla Windows
Pressione: `Win`
Digite: `terminal`
Abra: **Windows Terminal**

---

## 📺 PASSO 2: Entre no WSL Ubuntu

Você verá a tela assim:
```
PowerShell 7.4.0
Copyright (c) Microsoft Corporation.
PS C:\Users\click>
```

Digite:
```bash
wsl
```

Pressione: **Enter**

---

## ✅ VERIFICAÇÃO PASSO 2

Você vai ver algo assim:
```
click@DESKTOP-475SU8R:/mnt/c/Users/click$
```

✅ **Perfeito!** Você entrou no Ubuntu

---

## 📺 PASSO 3: Navegue até pasta Docker

Digite:
```bash
cd /mnt/c/fenix/markitdown/docker-mysql
```

Pressione: **Enter**

---

## ✅ VERIFICAÇÃO PASSO 3

Você vai ver:
```
click@DESKTOP-475SU8R:/mnt/c/fenix/markitdown/docker-mysql$
```

---

## 📺 PASSO 4: Execute o script

Digite:
```bash
bash setup-complete.sh
```

Pressione: **Enter**

---

## ⏳ AGUARDE 5-10 MINUTOS

O script vai fazer isto automaticamente:

```
1. ✅ Atualizar pacotes Ubuntu
2. ✅ Instalar Docker
3. ✅ Instalar Docker Compose
4. ✅ Iniciar serviço Docker
5. ✅ Subir container MySQL
6. ✅ Criar banco 'alfa_erp'
7. ✅ Criar tabela 'clientes'
8. ✅ Inserir dados de teste
9. ✅ Validar tudo
```

---

## 🎥 O que você vai ver na tela:

```
════════════════════════════════════════════
  🐳 Setup Completo Docker + MySQL
  Alfa ERP
════════════════════════════════════════════

PARTE 1️⃣  - Instalando Docker...
════════════════════════════════════════════

📦 Atualizando pacotes...
📥 Instalando dependências...
🔐 Adicionando repositório Docker...
🐳 Instalando Docker e Docker Compose...
🚀 Iniciando serviço Docker...
👤 Configurando permissões...
✓ Docker instalado!

PARTE 2️⃣  - Verificando instalação...
════════════════════════════════════════════

✓ Docker version 27.0.0+

PARTE 3️⃣  - Preparando estrutura...
════════════════════════════════════════════

✓ Diretórios criados

... (mais output)

════════════════════════════════════════════
  ✅ SETUP CONCLUÍDO COM SUCESSO!
════════════════════════════════════════════

📊 INFORMAÇÕES DE ACESSO
────────────────────────────────────────────

Host:     localhost
Port:     3306
Database: alfa_erp
User:     erp_user
Password: erp_password_123

... (mais informações)
```

---

## ✅ QUANDO VER ISSO:

```
════════════════════════════════════════════
  ✅ SETUP CONCLUÍDO COM SUCESSO!
════════════════════════════════════════════
```

🎉 **PRONTO! Docker + MySQL instalado!**

---

## 📺 PASSO 5: Verifique que funciona

Na mesma tela, digite:

```bash
docker ps
```

Pressione: **Enter**

---

## ✅ VERIFICAÇÃO FINAL

Você vai ver algo assim:

```
CONTAINER ID   IMAGE       COMMAND                  CREATED         STATUS              
abc1234def56   mysql:8.0   "docker-entrypoint..."   5 minutes ago    Up 5 minutes (healthy)
```

✅ **MySQL está rodando!**

---

## 🎯 PRONTO! Agora você tem:

```
✅ Docker instalado
✅ MySQL rodando
✅ Banco 'alfa_erp' criado
✅ Tabela 'clientes' criada
✅ Dados de teste inseridos
✅ Tudo funcionando!
```

---

## 🔄 Próximos passos (opcional)

### Se quiser testar no PowerShell (Windows):

Abra **outro Windows Terminal** (PowerShell):

```powershell
# Ver status
docker ps

# Ver logs
docker logs -f alfa_erp_mysql

# Conectar ao MySQL
docker exec -it alfa_erp_mysql mysql -u erp_user -perp_password_123 -D alfa_erp
```

---

## 🎬 Se der erro

### Erro: "bash: setup-complete.sh: No such file or directory"

```bash
# Verifique se está na pasta certa
pwd

# Esperado: /mnt/c/fenix/markitdown/docker-mysql

# Se não, navegue:
cd /mnt/c/fenix/markitdown/docker-mysql

# Confirme que arquivo existe:
ls -la setup-complete.sh

# Se não existir, execute:
bash install-docker-mysql.sh
```

### Erro: "sudo: command not found"

```bash
# Instale sudo
apt-get update
apt-get install -y sudo
```

### Erro: "Permission denied"

```bash
# Dê permissão ao script
chmod +x setup-complete.sh

# Depois execute:
bash setup-complete.sh
```

### Erro: "Cannot connect to Docker daemon"

```bash
# Inicie Docker
sudo service docker start

# Verifique
docker ps
```

---

## ⏹️ Para parar Docker depois

Se quiser parar MySQL (e não precisar mais):

```bash
# Parar
docker-compose down

# Reiniciar depois
docker-compose up -d
```

---

## 📚 Próximas leituras

Depois que Docker estiver rodando:

1. [DOCKER_SETUP_RESUMIDO.md](DOCKER_SETUP_RESUMIDO.md) — 5 min
2. [COMECE_AQUI.md](COMECE_AQUI.md) — 5 min
3. [DESENVOLVIMENTO_FLASK.md](DESENVOLVIMENTO_FLASK.md) — Como rodar Flask
4. [DESENVOLVIMENTO_FASTAPI_3.12.md](DESENVOLVIMENTO_FASTAPI_3.12.md) — Como rodar FastAPI

---

## 🎁 Depois, envie o DER do ERP

Quando Docker estiver rodando, envie:

```
ARQUIVO: DER do seu ERP
FORMATO: .sql, .png, .dbml ou texto

EU VOU CRIAR:
✅ SQL com todas as tabelas
✅ Models SQLAlchemy (Flask + FastAPI)
✅ Schemas Pydantic
✅ Services CRUD
✅ Rotas REST
✅ Testes

TEMPO: 2-4 horas
```

---

## ✨ TL;DR (Resumido)

```bash
wsl
cd /mnt/c/fenix/markitdown/docker-mysql
bash setup-complete.sh
# Aguarde 5-10 minutos
docker ps
# ✅ Pronto!
```

---

**Vamos lá! 🚀**

```bash
bash setup-complete.sh
```
