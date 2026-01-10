# 🐳 Quick Start — Docker MySQL para Alfa ERP

**Data:** 10 de janeiro de 2026

---

## ⚡ Setup rápido (5 minutos)

### 1️⃣ Abra PowerShell como Admin

```powershell
# Copie cada linha e execute
wsl --install
# [REINICIE O PC]

# Depois baixe Docker Desktop:
# https://www.docker.com/products/docker-desktop
# Instale normalmente
```

### 2️⃣ Verifique instalação

```powershell
docker --version
# Esperado: Docker version 27.0.0+
```

### 3️⃣ Suba MySQL

```powershell
cd c:\fenix\markitdown\docker-mysql
docker-compose up -d
```

### 4️⃣ Pronto!

```powershell
# Ver status
docker ps

# Conectar ao MySQL
docker exec -it alfa_erp_mysql mysql -u erp_user -perp_password_123
```

---

## 📋 Credenciais

```
Host:     localhost
Port:     3306
Database: alfa_erp
User:     erp_user
Pass:     erp_password_123
```

---

## 🔧 Comandos úteis

```powershell
# Status
docker ps

# Logs
docker logs -f alfa_erp_mysql

# Ver banco
docker exec -it alfa_erp_mysql mysql -u root -proot_password_123 -e "SHOW DATABASES;"

# Parar
docker-compose -f c:\fenix\markitdown\docker-mysql\docker-compose.yml down

# Reiniciar
docker-compose -f c:\fenix\markitdown\docker-mysql\docker-compose.yml down
docker-compose -f c:\fenix\markitdown\docker-mysql\docker-compose.yml up -d
```

---

## 📝 Envie seu DER!

Quando tiver o DER, envie em qualquer formato:
- ✅ Arquivo `.sql`
- ✅ Imagem (`.png`, `.jpg`)
- ✅ Arquivo `.dbml`
- ✅ Descrição em texto

**Vou gerar:**
- SQL completo com todas as tabelas
- Models SQLAlchemy
- Schemas Pydantic
- Serviços CRUD
- Endpoints REST
- Documentação

---

## ❌ Problemas?

| Problema | Solução |
|----------|---------|
| Porta 3306 ocupada | `netstat -aon \| findstr :3306` depois `taskkill /PID <pid> /F` |
| Docker não abre | Reinicie ou verifique Hyper-V |
| Não consegue conectar | `docker logs alfa_erp_mysql` e aguarde "Server startup complete" |

---

**Próximo passo:** Envie o DER! 🚀
