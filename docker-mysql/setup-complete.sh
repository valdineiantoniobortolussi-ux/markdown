#!/bin/bash
# ============================================
# Script Completo - Instalar Docker + Subir MySQL
# ============================================
# Copie e cole tudo isto direto no WSL Ubuntu
# Ou execute: bash setup-complete.sh

set -e

clear

echo "════════════════════════════════════════════"
echo "  🐳 Setup Completo Docker + MySQL"
echo "  Alfa ERP"
echo "════════════════════════════════════════════"
echo ""

# ============================================
# PARTE 1: INSTALAR DOCKER
# ============================================
echo "PARTE 1️⃣  - Instalando Docker..."
echo "════════════════════════════════════════════"
echo ""

echo "📦 Atualizando pacotes..."
sudo apt-get update > /dev/null 2>&1
sudo apt-get upgrade -y > /dev/null 2>&1

echo "📥 Instalando dependências..."
sudo apt-get install -y \
    apt-transport-https \
    ca-certificates \
    curl \
    gnupg \
    lsb-release \
    software-properties-common > /dev/null 2>&1

echo "🔐 Adicionando repositório Docker..."
curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo gpg --dearmor -o /usr/share/keyrings/docker-archive-keyring.gpg 2>/dev/null

echo \
  "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/docker-archive-keyring.gpg] https://download.docker.com/linux/ubuntu \
  $(lsb_release -cs) stable" | sudo tee /etc/apt/sources.list.d/docker.list > /dev/null

echo "🐳 Instalando Docker e Docker Compose..."
sudo apt-get update > /dev/null 2>&1
sudo apt-get install -y docker-ce docker-ce-cli containerd.io docker-compose-plugin > /dev/null 2>&1

echo "🚀 Iniciando serviço Docker..."
sudo service docker start > /dev/null 2>&1

echo "👤 Configurando permissões..."
sudo usermod -aG docker $USER 2>/dev/null || true
newgrp docker > /dev/null 2>&1 || true

echo "✓ Docker instalado!"
echo ""

# ============================================
# PARTE 2: VERIFICAR INSTALAÇÃO
# ============================================
echo "PARTE 2️⃣  - Verificando instalação..."
echo "════════════════════════════════════════════"
echo ""

DOCKER_VERSION=$(docker --version 2>/dev/null || echo "Docker não está pronto")
echo "✓ $DOCKER_VERSION"
echo ""

# ============================================
# PARTE 3: PREPARAR ESTRUTURA
# ============================================
echo "PARTE 3️⃣  - Preparando estrutura..."
echo "════════════════════════════════════════════"
echo ""

mkdir -p /mnt/c/fenix/markitdown/docker-mysql/init-scripts

echo "✓ Diretórios criados"
echo ""

# ============================================
# PARTE 4: VERIFICAR ARQUIVOS
# ============================================
echo "PARTE 4️⃣  - Verificando arquivos..."
echo "════════════════════════════════════════════"
echo ""

DOCKER_COMPOSE="/mnt/c/fenix/markitdown/docker-mysql/docker-compose.yml"
MY_CNF="/mnt/c/fenix/markitdown/docker-mysql/my.cnf"
SCHEMA="/mnt/c/fenix/markitdown/docker-mysql/init-scripts/01-create-schema.sql"

if [ -f "$DOCKER_COMPOSE" ]; then
    echo "✓ docker-compose.yml encontrado"
else
    echo "✗ docker-compose.yml NÃO encontrado"
fi

if [ -f "$MY_CNF" ]; then
    echo "✓ my.cnf encontrado"
else
    echo "✗ my.cnf NÃO encontrado"
fi

if [ -f "$SCHEMA" ]; then
    echo "✓ 01-create-schema.sql encontrado"
else
    echo "✗ 01-create-schema.sql NÃO encontrado"
fi

echo ""

# ============================================
# PARTE 5: SUBIR MYSQL
# ============================================
echo "PARTE 5️⃣  - Subindo MySQL..."
echo "════════════════════════════════════════════"
echo ""

cd /mnt/c/fenix/markitdown/docker-mysql

echo "🚀 Iniciando container MySQL..."
docker-compose up -d

echo "⏳ Aguardando inicialização (15 segundos)..."
sleep 15

echo ""

# ============================================
# PARTE 6: VALIDAR MYSQL
# ============================================
echo "PARTE 6️⃣  - Validando MySQL..."
echo "════════════════════════════════════════════"
echo ""

# Verificar se container está rodando
if docker ps | grep -q "alfa_erp_mysql"; then
    echo "✓ Container MySQL está rodando"
else
    echo "✗ Container MySQL não está rodando!"
    docker logs alfa_erp_mysql
    exit 1
fi

echo ""

# Verificar banco de dados
echo "Verificando bancos de dados..."
docker exec -it alfa_erp_mysql mysql -u erp_user -perp_password_123 -e "SHOW DATABASES;" 2>/dev/null | grep -q "alfa_erp"
if [ $? -eq 0 ]; then
    echo "✓ Banco 'alfa_erp' criado"
else
    echo "✗ Banco 'alfa_erp' não encontrado"
    exit 1
fi

echo ""

# Verificar tabelas
echo "Verificando tabelas..."
docker exec -it alfa_erp_mysql mysql -u erp_user -perp_password_123 -D alfa_erp -e "SHOW TABLES;" 2>/dev/null | grep -q "clientes"
if [ $? -eq 0 ]; then
    echo "✓ Tabela 'clientes' criada"
else
    echo "✗ Tabela 'clientes' não encontrada"
    exit 1
fi

echo ""

# Verificar dados
echo "Verificando dados de teste..."
COUNT=$(docker exec -it alfa_erp_mysql mysql -u erp_user -perp_password_123 -D alfa_erp -e "SELECT COUNT(*) FROM clientes;" 2>/dev/null | tail -1)
if [ "$COUNT" -ge 2 ]; then
    echo "✓ $COUNT registros de teste inseridos"
else
    echo "✗ Dados de teste não encontrados"
    exit 1
fi

echo ""

# ============================================
# RESUMO FINAL
# ============================================
clear

echo "════════════════════════════════════════════"
echo "  ✅ SETUP CONCLUÍDO COM SUCESSO!"
echo "════════════════════════════════════════════"
echo ""

echo "📊 INFORMAÇÕES DE ACESSO"
echo "────────────────────────────────────────────"
echo ""
echo "Host:     localhost"
echo "Port:     3306"
echo "Database: alfa_erp"
echo "User:     erp_user"
echo "Password: erp_password_123"
echo ""

echo "📋 COMANDOS ÚTEIS"
echo "────────────────────────────────────────────"
echo ""
echo "# Ver status"
echo "docker ps"
echo ""
echo "# Ver logs"
echo "docker logs -f alfa_erp_mysql"
echo ""
echo "# Conectar ao MySQL"
echo "docker exec -it alfa_erp_mysql mysql -u erp_user -perp_password_123 -D alfa_erp"
echo ""
echo "# Parar"
echo "docker-compose down"
echo ""
echo "# Reiniciar"
echo "docker-compose down && docker-compose up -d"
echo ""

echo "🚀 PRÓXIMAS ETAPAS"
echo "────────────────────────────────────────────"
echo ""
echo "1. ✅ Docker instalado e MySQL rodando"
echo "2. ⏳ Envie o DER do ERP (SQL, imagem ou descrição)"
echo "3. ⏳ Vou criar todas as tabelas + models + schemas + endpoints"
echo ""

echo "════════════════════════════════════════════"
echo ""
