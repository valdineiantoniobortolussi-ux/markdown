# 🎬 INSTRUÇÕES EXATAS — O QUE FAZER AGORA

**Data:** 10 de janeiro de 2026

---

## ⚡ Você tem 3 opções agora:

---

## OPÇÃO 1️⃣ : Instalar Docker + MySQL (RECOMENDADO)

### Passo 1: Abra Windows Terminal

Clique em **Windows** (ícone de janela) ou pressione **Win + X** → **Windows Terminal**

### Passo 2: Digite este comando

```bash
wsl
```

Você verá:
```
click@DESKTOP-475SU8R:/mnt/c/Users/click$
```

**Isso significa:** Você entrou no WSL Ubuntu

### Passo 3: Execute o script de instalação

```bash
cd /mnt/c/fenix/markitdown/docker-mysql && bash setup-complete.sh
```

**Isso vai:**
- ✅ Instalar Docker
- ✅ Instalar Docker Compose
- ✅ Subir container MySQL
- ✅ Criar banco `alfa_erp`
- ✅ Criar tabela `clientes`
- ✅ Inserir dados de teste

⏱️ **Tempo:** ~5-10 minutos

### Passo 4: Verifique

```bash
docker ps
```

Você vai ver algo assim:
```
CONTAINER ID   IMAGE       COMMAND                  STATUS
abc123def456   mysql:8.0   "docker-entrypoint..."   Up 2 minutes
```

✅ **Docker + MySQL está rodando!**

---

## OPÇÃO 2️⃣ : Ler Documentação Primeiro

Se preferir entender antes de fazer:

### Passo 1: Leia este documento (5 min)
📖 [DOCKER_SETUP_RESUMIDO.md](DOCKER_SETUP_RESUMIDO.md)

### Passo 2: Leia este (10 min)
📖 [INSTALACAO_DOCKER_WSL_UBUNTU.md](INSTALACAO_DOCKER_WSL_UBUNTU.md)

### Passo 3: Execute
```bash
cd /mnt/c/fenix/markitdown/docker-mysql && bash setup-complete.sh
```

---

## OPÇÃO 3️⃣ : Fazer Passo-a-Passo Manual

Se você quer aprender exatamente o que está fazendo:

### Passo 1: Abra Windows Terminal

```bash
wsl
```

### Passo 2: Atualize pacotes

```bash
sudo apt-get update
sudo apt-get upgrade -y
```

### Passo 3: Instale dependências

```bash
sudo apt-get install -y \
    apt-transport-https \
    ca-certificates \
    curl \
    gnupg \
    lsb-release \
    software-properties-common
```

### Passo 4: Adicione repositório Docker

```bash
curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo gpg --dearmor -o /usr/share/keyrings/docker-archive-keyring.gpg

echo \
  "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/docker-archive-keyring.gpg] https://download.docker.com/linux/ubuntu \
  $(lsb_release -cs) stable" | sudo tee /etc/apt/sources.list.d/docker.list > /dev/null
```

### Passo 5: Instale Docker

```bash
sudo apt-get update
sudo apt-get install -y docker-ce docker-ce-cli containerd.io docker-compose-plugin
```

### Passo 6: Inicie Docker

```bash
sudo service docker start
```

### Passo 7: Adicione suas permissões

```bash
sudo usermod -aG docker $USER
newgrp docker
```

### Passo 8: Verifique

```bash
docker --version
```

### Passo 9: Suba MySQL

```bash
cd /mnt/c/fenix/markitdown/docker-mysql
docker-compose up -d
```

### Passo 10: Aguarde 15 segundos

```bash
sleep 15 && docker ps
```

---

## ✅ DEPOIS QUE INSTALAR DOCKER

### Verifique que tudo funciona

```bash
# Ver se MySQL está rodando
docker ps

# Ver logs
docker logs -f alfa_erp_mysql

# Conectar ao banco
docker exec -it alfa_erp_mysql mysql -u erp_user -perp_password_123 -D alfa_erp

# Ver dados
SHOW TABLES;
SELECT * FROM clientes;
```

### Parar/Reiniciar depois

```bash
# Parar
docker-compose -f /mnt/c/fenix/markitdown/docker-mysql/docker-compose.yml down

# Reiniciar
docker-compose -f /mnt/c/fenix/markitdown/docker-mysql/docker-compose.yml up -d
```

---

## 🎯 ENTÃO, PRÓXIMO PASSO:

### Opção A: Rodar Flask
```powershell
# PowerShell (Windows)
. .venv-flask-3.12\Scripts\Activate.ps1
cd C:\fenix\markitdown\packages\alfa_erp_flask
flask run
```

Abra: **http://localhost:5000**

### Opção B: Rodar FastAPI
```powershell
# PowerShell (Windows)
. .venv-fastapi-3.12-opt\Scripts\Activate.ps1
cd C:\fenix\markitdown\packages\alfa_erp_fastapi_3p12_opt
uvicorn alfa_erp_fastapi_opt.main:app --reload
```

Abra: **http://localhost:8000/docs**

### Opção C: Fazer requisições

```bash
# Criar cliente
curl -X POST http://localhost:5000/api/v1/clientes \
  -H "Content-Type: application/json" \
  -d '{
    "codigo":"CLI001",
    "nome":"Meu Cliente",
    "email":"cliente@exemplo.com"
  }'

# Listar
curl http://localhost:5000/api/v1/clientes
```

---

## ⏳ AGUARDANDO O PRÓXIMO PASSO DE VOCÊ:

Depois que Docker + MySQL estiverem rodando, **você me envia:**

### ✉️ DER DO ERP

Escolha uma forma:

1. **Arquivo `.sql`** (com CREATE TABLE)
   ```sql
   CREATE TABLE vendas (
     id INT PRIMARY KEY,
     ...
   );
   ```

2. **Arquivo `.png` ou `.jpg`** (diagrama visual)
   - Scaneie ou printscreen do seu diagrama

3. **Arquivo `.dbml`** (DataModeler format)
   ```dbml
   Table vendas {
     id int [pk]
     ...
   }
   ```

4. **Descrição em texto**
   ```
   Tabelas:
   - Vendas (id, data, total, cliente_id)
   - Itens de Venda (id, venda_id, produto_id, qtd)
   - etc...
   ```

---

## 🎯 O QUE EU VOU FAZER COM O DER:

1. ✅ Analisar todas as tabelas e relacionamentos
2. ✅ Criar script SQL com CREATE TABLE COMPLETO
3. ✅ Gerar Models SQLAlchemy para Flask + FastAPI
4. ✅ Gerar Schemas Pydantic para Flask + FastAPI
5. ✅ Criar Services CRUD para Flask + FastAPI
6. ✅ Criar Rotas REST para Flask + FastAPI
7. ✅ Criar testes unitários
8. ✅ Documentar tudo

**Tempo:** 2-4 horas

---

## 📋 RESUMO DO FLUXO:

```
Hoje:
  1. Você instala Docker (5 min)
  2. MySQL está rodando ✅
  
Amanhã:
  3. Você envia DER do ERP
  4. Eu crio SQL + Models + Schemas + Services + Routes (2-4h)
  5. Você testa tudo ✅
  
Próximos dias:
  6. Adicionar mais módulos
  7. Benchmarks e otimizações
  8. Deploy em produção
```

---

## 🎓 PERGUNTAS FREQUENTES

### P: Preciso instalar algo no Windows?
**R:** Não! Docker já está em seu WSL Ubuntu. Só rode o script.

### P: Meu Docker não inicia?
**R:** Execute: `sudo service docker start`

### P: Mysql não responde?
**R:** Aguarde 20 segundos e tente: `docker logs -f alfa_erp_mysql`

### P: Qual porta está o MySQL?
**R:** `localhost:3306` (padrão)

### P: Qual a senha?
**R:** `erp_password_123` (usuário: `erp_user`)

### P: Como conecto ao MySQL?
**R:** `docker exec -it alfa_erp_mysql mysql -u erp_user -perp_password_123`

### P: Como paro o Docker?
**R:** `docker-compose down` (da pasta docker-mysql)

### P: Como reinicio?
**R:** `docker-compose up -d` (da pasta docker-mysql)

---

## 🚀 COMECE AGORA!

**Copie e cole no seu WSL Ubuntu:**

```bash
cd /mnt/c/fenix/markitdown/docker-mysql && bash setup-complete.sh
```

**Depois:**
- ✅ Docker instalado
- ✅ MySQL rodando
- ✅ Banco criado
- ✅ Pronto para próximas fases!

---

## 📞 DÚVIDAS?

Verifique estes documentos (em ordem de prioridade):

1. [DOCKER_SETUP_RESUMIDO.md](DOCKER_SETUP_RESUMIDO.md) — Rápido
2. [DOCKER_MYSQL_QUICKSTART.md](DOCKER_MYSQL_QUICKSTART.md) — Referência
3. [INSTALACAO_DOCKER_WSL_UBUNTU.md](INSTALACAO_DOCKER_WSL_UBUNTU.md) — Detalhado
4. [INDICE_DOCUMENTACAO_COMPLETA.md](INDICE_DOCUMENTACAO_COMPLETA.md) — Tudo

---

**Vamos lá! 🚀**

**Instale Docker e envie o DER!**

---

**Data:** 10 de janeiro de 2026  
**Próximo:** Aguardando sua ação
