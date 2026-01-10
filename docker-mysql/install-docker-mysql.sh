#!/bin/bash
# ============================================
# Script de Instalação - Docker + MySQL no WSL
# ============================================
# Ejecute com: bash install-docker-mysql.sh

set -e

echo "════════════════════════════════════════════"
echo "  🐳 Instalando Docker + MySQL no WSL"
echo "════════════════════════════════════════════"
echo ""

# ============================================
# 1. Atualizar pacotes
# ============================================
echo "📦 Atualizando pacotes do sistema..."
sudo apt-get update
sudo apt-get upgrade -y

# ============================================
# 2. Instalar dependências
# ============================================
echo "📥 Instalando dependências..."
sudo apt-get install -y \
    apt-transport-https \
    ca-certificates \
    curl \
    gnupg \
    lsb-release \
    software-properties-common

# ============================================
# 3. Adicionar repositório Docker
# ============================================
echo "🔐 Adicionando repositório Docker..."
curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo gpg --dearmor -o /usr/share/keyrings/docker-archive-keyring.gpg

echo \
  "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/docker-archive-keyring.gpg] https://download.docker.com/linux/ubuntu \
  $(lsb_release -cs) stable" | sudo tee /etc/apt/sources.list.d/docker.list > /dev/null

# ============================================
# 4. Instalar Docker
# ============================================
echo "🐳 Instalando Docker..."
sudo apt-get update
sudo apt-get install -y docker-ce docker-ce-cli containerd.io docker-compose-plugin

# ============================================
# 5. Iniciar serviço Docker
# ============================================
echo "🚀 Iniciando serviço Docker..."
sudo service docker start

# ============================================
# 6. Adicionar usuário ao grupo docker
# ============================================
echo "👤 Configurando permissões..."
sudo usermod -aG docker $USER
newgrp docker

# ============================================
# 7. Verificar instalação
# ============================================
echo ""
echo "════════════════════════════════════════════"
echo "✅ Verificando instalação..."
echo "════════════════════════════════════════════"
echo ""

docker --version
echo ""

# ============================================
# 8. Criar estrutura de diretórios
# ============================================
echo "📁 Criando estrutura de diretórios..."
mkdir -p /mnt/c/fenix/markitdown/docker-mysql/init-scripts

# ============================================
# 9. Pronto!
# ============================================
echo ""
echo "════════════════════════════════════════════"
echo "✓ Instalação concluída!"
echo "════════════════════════════════════════════"
echo ""
echo "Próximos passos:"
echo "1. Copie os arquivos para docker-mysql/"
echo "   - docker-compose.yml"
echo "   - my.cnf"
echo "   - init-scripts/01-create-schema.sql"
echo ""
echo "2. Execute:"
echo "   cd /mnt/c/fenix/markitdown/docker-mysql"
echo "   docker-compose up -d"
echo ""
echo "3. Verifique:"
echo "   docker ps"
echo ""
