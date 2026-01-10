# 🐳 Instalação de Docker no WSL para MySQL — Guia Completo

**Data:** 10 de janeiro de 2026  
**Status:** 📋 Pronto para instalação  
**Destino:** MySQL Database para Alfa ERP

---

## 🎯 Objetivo

Configurar um ambiente Docker no WSL (Windows Subsystem for Linux) com MySQL para hospedar o banco de dados do ERP Alfa.

---

## ⚠️ Pré-requisitos

- ✅ Windows 10 versão 19041+ ou Windows 11
- ✅ Virtualization habilitada no BIOS (Hyper-V)
- ✅ ~10 GB de espaço em disco livre
- ✅ Acesso administrativo no Windows

**Verificar:**
```powershell
# Verificar versão Windows
[Environment]::OSVersion.Version

# Verificar Hyper-V habilitado
Get-WindowsOptionalFeature -Online -FeatureName Microsoft-Hyper-V | Select-Object -ExpandProperty State
```

---

## 📋 Passo 1: Instalar WSL2

### 1.1 Abra PowerShell como Administrador

```powershell
# Cole este comando (copia + cola no PowerShell como Admin)
wsl --install
```

**O que faz:** Instala WSL2 + Ubuntu-22.04 padrão

⏳ **Tempo:** 5-15 minutos (depende de internet)

### 1.2 Reinicie o computador

```powershell
# Comando opcional (Windows vai pedindo para reiniciar)
Restart-Computer
```

### 1.3 Verifique instalação

```powershell
wsl --list --verbose
```

**Esperado:**
```
  NAME                    STATE           VERSION
* Ubuntu                  Running         2
```

---

## 🐳 Passo 2: Instalar Docker Desktop para Windows

### 2.1 Download

Acesse: **https://www.docker.com/products/docker-desktop**

Clique em "Download for Windows"

### 2.2 Instale normalmente

- Execute `Docker Desktop Installer.exe`
- Clique "Next" até finalizar
- ✅ Marcar "Use WSL2 instead of Hyper-V"
- Reinicie se solicitado

### 2.3 Verifique instalação

```powershell
# No PowerShell
docker --version
docker run hello-world
```

**Esperado:**
```
Docker version 27.0.0 (ou mais recente)
Hello from Docker!
```

---

## 🗄️ Passo 3: Criar estrutura Docker para MySQL

Vou fornecer os arquivos. **Copie exatamente como está:**

### 3.1 Crie pasta para MySQL

```powershell
cd c:\fenix\markitdown
mkdir docker-mysql -Force
cd docker-mysql
```

### 3.2 Crie o arquivo `docker-compose.yml`

**Salve este arquivo em `c:\fenix\markitdown\docker-mysql\docker-compose.yml`:**

```yaml
version: '3.8'

services:
  mysql:
    image: mysql:8.0
    container_name: alfa_erp_mysql
    restart: unless-stopped
    
    ports:
      - "3306:3306"
    
    environment:
      MYSQL_ROOT_PASSWORD: root_password_123
      MYSQL_DATABASE: alfa_erp
      MYSQL_USER: erp_user
      MYSQL_PASSWORD: erp_password_123
      TZ: 'America/Sao_Paulo'
    
    volumes:
      - mysql_data:/var/lib/mysql
      - ./init-scripts:/docker-entrypoint-initdb.d
      - ./my.cnf:/etc/mysql/conf.d/my.cnf
    
    healthcheck:
      test: ["CMD", "mysqladmin", "ping", "-h", "localhost"]
      timeout: 20s
      retries: 10
      interval: 10s
    
    networks:
      - alfa_network

volumes:
  mysql_data:
    driver: local

networks:
  alfa_network:
    driver: bridge
```

### 3.3 Crie arquivo de configuração MySQL

**Salve em `c:\fenix\markitdown\docker-mysql\my.cnf`:**

```ini
[mysqld]
# Charset e Collation
character-set-server=utf8mb4
collation-server=utf8mb4_unicode_ci
default-character-set=utf8mb4

# Performance
max_connections=1000
max_allowed_packet=256M
wait_timeout=28800
net_read_timeout=30
net_write_timeout=60

# Logging
log_error=/var/log/mysql/error.log
slow_query_log=1
slow_query_log_file=/var/log/mysql/slow.log
long_query_time=2

# InnoDB
default_storage_engine=InnoDB
innodb_buffer_pool_size=256M
innodb_log_file_size=100M

[client]
default-character-set=utf8mb4
```

### 3.4 Crie pasta para scripts de inicialização

```powershell
cd c:\fenix\markitdown\docker-mysql
mkdir init-scripts -Force
cd init-scripts
```

**Salve arquivo `01-create-schema.sql` em `init-scripts/`:**

```sql
-- ============================================
-- ALFA ERP - SCHEMA INICIAL
-- ============================================
-- Este arquivo será executado automaticamente
-- quando o container MySQL iniciar pela primeira vez

USE alfa_erp;

-- ============================================
-- TABELAS BÁSICAS (Clientes)
-- ============================================

CREATE TABLE IF NOT EXISTS clientes (
    id_cliente INT AUTO_INCREMENT PRIMARY KEY,
    codigo VARCHAR(50) NOT NULL UNIQUE,
    nome VARCHAR(200) NOT NULL,
    razao_social VARCHAR(300),
    cnpj VARCHAR(18) UNIQUE,
    cpf VARCHAR(14) UNIQUE,
    email VARCHAR(150),
    telefone VARCHAR(20),
    celular VARCHAR(20),
    endereco VARCHAR(300),
    numero VARCHAR(20),
    complemento VARCHAR(150),
    bairro VARCHAR(100),
    cidade VARCHAR(100),
    estado CHAR(2),
    cep VARCHAR(10),
    limite_credito DECIMAL(15,2) DEFAULT 0.00,
    credito_utilizado DECIMAL(15,2) DEFAULT 0.00,
    ativo BOOLEAN DEFAULT TRUE,
    data_cadastro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    data_atualizacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    
    INDEX idx_codigo (codigo),
    INDEX idx_email (email),
    INDEX idx_ativo (ativo),
    INDEX idx_data_cadastro (data_cadastro)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ============================================
-- PLACEHOLDER: OUTRAS TABELAS
-- ============================================
-- As próximas tabelas serão criadas quando você
-- fornecer o DER completo do ERP:
-- - Vendas
-- - Itens de Venda
-- - NFe
-- - NFS-e
-- - Compras
-- - Itens de Compra
-- - Estoque
-- - Movimentação de Estoque
-- - Categorias
-- - Produtos
-- - Fornecedores
-- - etc...

-- ============================================
-- DADOS INICIAIS (SEED)
-- ============================================

INSERT INTO clientes (codigo, nome, email, telefone, ativo) VALUES
('CLI001', 'Cliente Teste 1', 'cliente1@teste.com', '(11) 98765-4321', TRUE),
('CLI002', 'Cliente Teste 2', 'cliente2@teste.com', '(11) 99999-8888', TRUE);

-- ============================================
-- PERMISSÕES
-- ============================================

GRANT ALL PRIVILEGES ON alfa_erp.* TO 'erp_user'@'%';
FLUSH PRIVILEGES;
```

---

## 🚀 Passo 4: Iniciar MySQL com Docker

### 4.1 Navegue até pasta docker-mysql

```powershell
cd c:\fenix\markitdown\docker-mysql
```

### 4.2 Suba o container MySQL

```powershell
docker-compose up -d
```

**Esperado:**
```
Creating alfa_erp_mysql ... done
```

### 4.3 Verifique status

```powershell
docker ps
```

**Esperado:**
```
CONTAINER ID   IMAGE       COMMAND                  CREATED         STATUS                   PORTS
abc1234def56   mysql:8.0   "docker-entrypoint..."   2 minutes ago    Up 2 minutes (healthy)   0.0.0.0:3306->3306/tcp
```

### 4.4 Veja logs

```powershell
docker logs alfa_erp_mysql
```

**Procure por:**
```
... [System] [MY-013577] [Server] Initialization of InnoDB is in progress.
... [System] [MY-013579] [Server] InnoDB initialization has started.
... [System] [MY-013628] [Server] Server startup complete
```

---

## 🔗 Passo 5: Conectar ao MySQL

### 5.1 Opção A: Usando MySQL CLI (na máquina local)

#### Instale MySQL Client (se ainda não tiver)

```powershell
# Baixe em: https://dev.mysql.com/downloads/mysql/
# Ou use Chocolatey:
choco install mysql -y
```

#### Conecte

```powershell
mysql -h 127.0.0.1 -u erp_user -p

# Senha: erp_password_123
```

#### Verifique banco

```sql
SHOW DATABASES;
USE alfa_erp;
SHOW TABLES;
SELECT * FROM clientes;
```

### 5.2 Opção B: Usando DBeaver (GUI)

1. Baixe: https://dbeaver.io/download/
2. Abra DBeaver
3. File → New → Database Connection
4. Escolha MySQL → Next
5. Preencha:
   - **Server Host:** `localhost` ou `127.0.0.1`
   - **Port:** `3306`
   - **Database:** `alfa_erp`
   - **Username:** `erp_user`
   - **Password:** `erp_password_123`
6. Clique "Test Connection" → OK

### 5.3 Opção C: Usando Python (via aplicação Flask/FastAPI)

```python
from sqlalchemy import create_engine

# Conexão MySQL via Docker
DATABASE_URL = "mysql+pymysql://erp_user:erp_password_123@localhost:3306/alfa_erp"
engine = create_engine(DATABASE_URL)

# Testar
with engine.connect() as conn:
    result = conn.execute("SELECT 1")
    print("✓ Conectado ao MySQL!")
```

---

## 📊 Passo 6: Conectar Flask/FastAPI ao MySQL

### 6.1 Atualize `config.py` em ambos projetos

#### **Para Flask** (`packages/alfa_erp_flask/src/alfa_erp_flask/config.py`):

```python
import os
from datetime import timedelta

class Config:
    """Configuração base"""
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JSON_SORT_KEYS = False

class DevelopmentConfig(Config):
    """Desenvolvimento"""
    DEBUG = True
    SQLALCHEMY_ECHO = True
    # SQLite para testes rápidos
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        'DATABASE_URL',
        'sqlite:///./alfa_erp.db'
    )

class DockerMySQLConfig(Config):
    """Docker MySQL"""
    DEBUG = True
    SQLALCHEMY_ECHO = True
    # Conectar ao MySQL via Docker
    SQLALCHEMY_DATABASE_URI = (
        'mysql+pymysql://erp_user:erp_password_123@localhost:3306/alfa_erp'
    )

class ProductionConfig(Config):
    """Produção"""
    DEBUG = False
    SQLALCHEMY_ECHO = False
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL')
```

#### **Para FastAPI** (`packages/alfa_erp_fastapi_3p12_opt/src/alfa_erp_fastapi_opt/config.py`):

```python
from pydantic_settings import BaseSettings
from functools import lru_cache

class Settings(BaseSettings):
    APP_NAME: str = "Alfa ERP FastAPI"
    DEBUG: bool = True
    DATABASE_URL: str = "sqlite:///./alfa_erp_fastapi.db"
    
    class Config:
        env_file = ".env"

class DockerMySQLSettings(BaseSettings):
    APP_NAME: str = "Alfa ERP FastAPI"
    DEBUG: bool = True
    DATABASE_URL: str = "mysql+aiomysql://erp_user:erp_password_123@localhost:3306/alfa_erp"
    
    class Config:
        env_file = ".env"

@lru_cache()
def get_settings():
    return Settings()

@lru_cache()
def get_docker_settings():
    return DockerMySQLSettings()
```

---

## 🛑 Passo 7: Parar/Reiniciar MySQL

### Parar

```powershell
docker-compose -f c:\fenix\markitdown\docker-mysql\docker-compose.yml down
```

### Reiniciar

```powershell
docker-compose -f c:\fenix\markitdown\docker-mysql\docker-compose.yml up -d
```

### Ver logs

```powershell
docker logs -f alfa_erp_mysql
```

### Acessar shell MySQL

```powershell
docker exec -it alfa_erp_mysql mysql -u erp_user -p
# Senha: erp_password_123
```

---

## 📝 Credenciais de Acesso

| Parâmetro | Valor |
|-----------|-------|
| **Host** | `localhost` ou `127.0.0.1` |
| **Port** | `3306` |
| **Database** | `alfa_erp` |
| **Root User** | `root` |
| **Root Password** | `root_password_123` |
| **App User** | `erp_user` |
| **App Password** | `erp_password_123` |

---

## 🔄 Próximo: Enviar DER do ERP

Quando você enviar o **Diagrama de Entidade-Relacionamento (DER)** completo do ERP, vou:

1. ✅ Criar script SQL com TODAS as tabelas
2. ✅ Aplicar ao container MySQL automaticamente
3. ✅ Gerar modelos SQLAlchemy (models) para Flask e FastAPI
4. ✅ Atualizar schemas Pydantic
5. ✅ Criar services CRUD para cada módulo
6. ✅ Criar endpoints REST para cada tabela
7. ✅ Documentar tudo

**Como enviar o DER:**
- Arquivo `.sql` com CREATE TABLE
- Arquivo `.png` / `.jpg` com diagrama visual
- Arquivo `.dbml` (DataModeler format)
- Descrição em texto (tabelas + campos + relacionamentos)

---

## ✅ Checklist de validação

- [ ] WSL instalado (`wsl --list`)
- [ ] Docker Desktop instalado (`docker --version`)
- [ ] Pasta `docker-mysql` criada com 3 arquivos
- [ ] MySQL container rodando (`docker ps`)
- [ ] Consegue conectar (`mysql -h localhost -u erp_user -p`)
- [ ] Banco `alfa_erp` criado
- [ ] Tabela `clientes` existe (`SHOW TABLES;`)

---

## 📚 Referências

- WSL Docs: https://learn.microsoft.com/en-us/windows/wsl/
- Docker Docs: https://docs.docker.com/
- MySQL Docker Hub: https://hub.docker.com/_/mysql
- DBeaver: https://dbeaver.io/

---

## 🎯 Resumo

**Você precisará fazer:**

1. Abrir PowerShell como Admin
2. Rodar: `wsl --install` (reiniciar depois)
3. Baixar e instalar Docker Desktop
4. Copiar 3 arquivos (`docker-compose.yml`, `my.cnf`, `01-create-schema.sql`)
5. Rodar: `docker-compose up -d` na pasta `docker-mysql`
6. Conectar ao MySQL e validar
7. **Enviar o DER do ERP quando estiver pronto!**

**Tempo total:** ~30 minutos (internet + instalação)

---

**Estou aqui para ajudar assim que você enviar o DER!** 🚀
