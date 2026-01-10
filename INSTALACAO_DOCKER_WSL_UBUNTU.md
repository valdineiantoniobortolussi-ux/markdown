# 🐳 Instalação Docker no WSL (Ubuntu) - Guia Prático

**Data:** 10 de janeiro de 2026  
**Status:** ✅ Ubuntu já instalado

---

## ✅ Situação Atual

Você já tem:
- ✅ Windows 10/11
- ✅ WSL2 ativado
- ✅ Ubuntu instalado (`click@DESKTOP-475SU8R`)

Faltam:
- ⏳ Docker instalado no Ubuntu
- ⏳ Docker Compose
- ⏳ MySQL container rodando

---

## 🚀 Instalação Rápida (Option A - Automática)

### Passo 1: Abra Ubuntu no Windows Terminal

```powershell
# PowerShell
wsl
```

Você verá:
```
click@DESKTOP-475SU8R:/mnt/c/Users/click$
```

### Passo 2: Navegue até pasta do script

```bash
cd /mnt/c/fenix/markitdown/docker-mysql
```

### Passo 3: Execute o script de instalação

```bash
bash install-docker-mysql.sh
```

**O que faz:**
- Atualiza pacotes do Ubuntu
- Adiciona repositório oficial Docker
- Instala Docker + Docker Compose
- Inicia serviço Docker
- Configura permissões de usuário
- Cria pastas necessárias

⏳ **Tempo:** ~5-10 minutos (depende da internet)

### Passo 4: Verifique instalação

```bash
docker --version
```

**Esperado:**
```
Docker version 27.0.0 (ou mais recente)
```

---

## 🚀 Instalação Manual (Option B - Passo a Passo)

Se preferir fazer manualmente:

### Passo 1: Atualizar pacotes

```bash
sudo apt-get update
sudo apt-get upgrade -y
```

### Passo 2: Instalar dependências

```bash
sudo apt-get install -y \
    apt-transport-https \
    ca-certificates \
    curl \
    gnupg \
    lsb-release \
    software-properties-common
```

### Passo 3: Adicionar repositório Docker

```bash
curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo gpg --dearmor -o /usr/share/keyrings/docker-archive-keyring.gpg

echo \
  "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/docker-archive-keyring.gpg] https://download.docker.com/linux/ubuntu \
  $(lsb_release -cs) stable" | sudo tee /etc/apt/sources.list.d/docker.list > /dev/null
```

### Passo 4: Instalar Docker

```bash
sudo apt-get update
sudo apt-get install -y docker-ce docker-ce-cli containerd.io docker-compose-plugin
```

### Passo 5: Iniciar serviço

```bash
sudo service docker start
```

### Passo 6: Adicionar usuário ao grupo docker

```bash
sudo usermod -aG docker $USER
newgrp docker
```

### Passo 7: Verificar

```bash
docker --version
docker run hello-world
```

---

## 📁 Verificar Arquivos Necessários

Confirme que você tem os 3 arquivos em `docker-mysql/`:

```bash
ls -la /mnt/c/fenix/markitdown/docker-mysql/
```

**Esperado:**
```
docker-compose.yml          ✓
my.cnf                      ✓
init-scripts/
  01-create-schema.sql      ✓
manage-docker.ps1           (PowerShell - opcional)
install-docker-mysql.sh     (Este script)
```

---

## 🚀 Passo 3: Subir MySQL Container

### 3.1 Navegue até pasta

```bash
cd /mnt/c/fenix/markitdown/docker-mysql
```

### 3.2 Inicie container

```bash
docker-compose up -d
```

**Esperado:**
```
Creating alfa_erp_mysql ... done
```

### 3.3 Aguarde inicialização (~10 segundos)

```bash
sleep 10
docker ps
```

**Esperado:**
```
CONTAINER ID   IMAGE       COMMAND                  CREATED      STATUS              PORTS
abc1234def56   mysql:8.0   "docker-entrypoint..."   1 min ago    Up 1 min (healthy)  0.0.0.0:3306->3306/tcp
```

### 3.4 Verifique banco de dados

```bash
docker exec -it alfa_erp_mysql mysql -u erp_user -perp_password_123 -e "SHOW DATABASES;"
```

**Esperado:**
```
+--------------------+
| Database           |
+--------------------+
| information_schema |
| alfa_erp           |
| mysql              |
| performance_schema |
| sys                |
+--------------------+
```

### 3.5 Verifique tabelas

```bash
docker exec -it alfa_erp_mysql mysql -u erp_user -perp_password_123 -D alfa_erp -e "SHOW TABLES;"
```

**Esperado:**
```
+--------------------+
| Tables_in_alfa_erp |
+--------------------+
| clientes           |
+--------------------+
```

### 3.6 Verifique dados de teste

```bash
docker exec -it alfa_erp_mysql mysql -u erp_user -perp_password_123 -D alfa_erp -e "SELECT * FROM clientes;"
```

**Esperado:**
```
+--------+------+--------------------+--------------------+
| codigo | nome | email              | ativo              |
+--------+------+--------------------+--------------------+
| CLI001 | Cliente Teste 1    | cliente1@teste.com | 1                  |
| CLI002 | Cliente Teste 2    | cliente2@teste.com | 1                  |
+--------+------+--------------------+--------------------+
```

---

## 🔧 Comandos Úteis no WSL

```bash
# Ver status
docker ps

# Ver logs
docker logs -f alfa_erp_mysql

# Acessar shell MySQL
docker exec -it alfa_erp_mysql mysql -u erp_user -perp_password_123 -D alfa_erp

# Parar container
docker-compose down

# Reiniciar container
docker-compose down
docker-compose up -d

# Limpar volumes (CUIDADO - deleta dados!)
docker-compose down -v

# Ver estatísticas
docker stats alfa_erp_mysql
```

---

## 💾 Conectar Flask/FastAPI ao MySQL

### Para Python (ambos projetos)

**Instale driver MySQL para Python:**

```bash
# No Windows (PowerShell)
# Ativar .venv-flask-3.12
. .venv-flask-3.12\Scripts\Activate.ps1
uv pip install pymysql

# Ativar .venv-fastapi-3.12-opt
. .venv-fastapi-3.12-opt\Scripts\Activate.ps1
uv pip install aiomysql
```

**String de conexão:**

```python
# Flask
SQLALCHEMY_DATABASE_URI = "mysql+pymysql://erp_user:erp_password_123@localhost:3306/alfa_erp"

# FastAPI
DATABASE_URL = "mysql+aiomysql://erp_user:erp_password_123@localhost:3306/alfa_erp"
```

---

## 🔗 Acesso ao MySQL

| Cliente | Comando | Notas |
|---------|---------|-------|
| **MySQL CLI** | `docker exec -it alfa_erp_mysql mysql -u erp_user -perp_password_123 -D alfa_erp` | No WSL |
| **Python** | `pymysql.connect(host='localhost', user='erp_user', password='erp_password_123')` | No Windows |
| **DBeaver** | Host: `localhost`, Port: `3306`, User: `erp_user` | GUI Windows |
| **Python FastAPI** | `aiomysql.create_pool(...)` | Async |

---

## ✅ Checklist Final

- [ ] Docker instalado (`docker --version`)
- [ ] Docker rodando (`docker ps`)
- [ ] MySQL container rodando (`docker ps`)
- [ ] Banco `alfa_erp` criado
- [ ] Tabela `clientes` existe
- [ ] Dados de teste inseridos
- [ ] Consegue conectar via MySQL CLI

---

## 📊 Estrutura de Diretórios

```
/mnt/c/fenix/markitdown/
├── docker-mysql/
│   ├── docker-compose.yml      ✓ Container MySQL
│   ├── my.cnf                  ✓ Configurações
│   ├── init-scripts/
│   │   └── 01-create-schema.sql ✓ Tabelas iniciais
│   ├── install-docker-mysql.sh ✓ Script automático
│   └── manage-docker.ps1       (PowerShell)
│
└── packages/
    ├── alfa_erp_flask/
    │   └── Pronto para conectar ao MySQL
    └── alfa_erp_fastapi_3p12_opt/
        └── Pronto para conectar ao MySQL
```

---

## 🎯 Próximo: Enviar DER do ERP

Quando Docker e MySQL estiverem rodando:

1. ✅ Envie o DER (Diagrama de Entidade-Relacionamento)
2. Vou criar script SQL com TODAS as tabelas
3. Vou gerar Models SQLAlchemy (Flask + FastAPI)
4. Vou gerar Schemas Pydantic
5. Vou criar Services CRUD
6. Vou criar Rotas REST
7. Vou documentar tudo

---

## 💡 Dicas Importantes

### WSL não inicia Docker automaticamente

Se receber erro "Cannot connect to Docker daemon":

```bash
sudo service docker start
```

Ou adicione ao `.bashrc` para iniciar automaticamente:

```bash
echo "sudo service docker start" >> ~/.bashrc
```

### Porta 3306 ocupada

Se MySQL ou outro serviço está usando porta:

```bash
# Ver processo
netstat -tulpn | grep 3306

# Matar processo
sudo kill -9 <PID>

# Ou usar porta diferente em docker-compose.yml
# Mudar: "3306:3306" para "3307:3306"
```

### Permissão negada ao docker

Se erro de permissão:

```bash
sudo usermod -aG docker $USER
newgrp docker

# Ou rode como root (não recomendado)
sudo docker ps
```

---

## 📞 Suporte

**Se algo der erro, tente:**

1. `docker logs -f alfa_erp_mysql` (ver logs detalhados)
2. `docker-compose down && docker-compose up -d` (reiniciar)
3. `docker system prune` (limpar caches)
4. Reiniciar WSL: `wsl --shutdown` (no PowerShell)

---

## 🎉 Pronto!

Você agora tem:
- ✅ WSL2 com Ubuntu
- ✅ Docker instalado
- ✅ MySQL rodando em container
- ✅ Banco `alfa_erp` criado
- ✅ Tabela `clientes` com dados de teste
- ✅ Pronto para receber o DER completo!

**Próxima etapa:** Envie o DER do ERP! 🚀
