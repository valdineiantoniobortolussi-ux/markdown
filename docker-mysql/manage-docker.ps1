# ============================================
# SCRIPT DE GERENCIAMENTO DOCKER MYSQL
# ============================================
# Use: .\manage-docker.ps1 <comando>
# Comandos: start | stop | restart | status | logs | shell | health

param(
    [Parameter(Mandatory=$true)]
    [ValidateSet('start', 'stop', 'restart', 'status', 'logs', 'shell', 'health')]
    [string]$Command
)

$dockerMysqlPath = "c:\fenix\markitdown\docker-mysql"
$containerName = "alfa_erp_mysql"
$dbUser = "erp_user"
$dbPassword = "erp_password_123"
$dbName = "alfa_erp"

Write-Host "════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host "  Gerenciador Docker MySQL - Alfa ERP" -ForegroundColor Cyan
Write-Host "════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host ""

switch ($Command) {
    
    "start" {
        Write-Host "🚀 Iniciando MySQL..." -ForegroundColor Green
        Set-Location $dockerMysqlPath
        docker-compose up -d
        Write-Host "✓ MySQL iniciado!" -ForegroundColor Green
        Start-Sleep -Seconds 3
        .\manage-docker.ps1 status
    }
    
    "stop" {
        Write-Host "⏹️  Parando MySQL..." -ForegroundColor Yellow
        Set-Location $dockerMysqlPath
        docker-compose down
        Write-Host "✓ MySQL parado!" -ForegroundColor Green
    }
    
    "restart" {
        Write-Host "🔄 Reiniciando MySQL..." -ForegroundColor Yellow
        Set-Location $dockerMysqlPath
        docker-compose down
        Start-Sleep -Seconds 2
        docker-compose up -d
        Write-Host "✓ MySQL reiniciado!" -ForegroundColor Green
        Start-Sleep -Seconds 3
        .\manage-docker.ps1 status
    }
    
    "status" {
        Write-Host "📊 Status do container:" -ForegroundColor Cyan
        $status = docker ps --filter "name=$containerName" --format "table {{.ID}}\t{{.Names}}\t{{.Status}}\t{{.Ports}}"
        if ($status) {
            Write-Host "$status" -ForegroundColor Green
            Write-Host ""
            Write-Host "✓ MySQL está rodando!" -ForegroundColor Green
            Write-Host ""
            Write-Host "📌 Detalhes de conexão:" -ForegroundColor Cyan
            Write-Host "   Host: localhost" -ForegroundColor White
            Write-Host "   Port: 3306" -ForegroundColor White
            Write-Host "   User: $dbUser" -ForegroundColor White
            Write-Host "   Database: $dbName" -ForegroundColor White
            Write-Host ""
        } else {
            Write-Host "✗ MySQL não está rodando!" -ForegroundColor Red
            Write-Host "  Use: .\manage-docker.ps1 start" -ForegroundColor Yellow
        }
    }
    
    "logs" {
        Write-Host "📝 Mostrando logs (Ctrl+C para sair):" -ForegroundColor Cyan
        docker logs -f $containerName
    }
    
    "shell" {
        Write-Host "🔌 Conectando ao MySQL..." -ForegroundColor Cyan
        docker exec -it $containerName mysql -u $dbUser -p$dbPassword -D $dbName
    }
    
    "health" {
        Write-Host "🏥 Verificando saúde do MySQL..." -ForegroundColor Cyan
        $health = docker exec $containerName mysqladmin ping -u root -proot_password_123
        if ($LASTEXITCODE -eq 0) {
            Write-Host "✓ MySQL respondendo normalmente" -ForegroundColor Green
            Write-Host ""
            Write-Host "📊 Informações do banco:" -ForegroundColor Cyan
            docker exec $containerName mysql -u root -proot_password_123 -e "SELECT @@version, @@hostname, DATABASE();" 2>$null
        } else {
            Write-Host "✗ MySQL não respondendo!" -ForegroundColor Red
        }
    }
}

Write-Host ""
Write-Host "════════════════════════════════════════════" -ForegroundColor Cyan
