param(
    [string]$Name = $(Split-Path -Leaf (Get-Location)),
    [string]$Visibility = 'public'
)

Write-Host "Criando repositório GitHub: $Name (visibilidade: $Visibility)"

# Requer GH CLI autenticado: gh auth login
if (-not (Get-Command gh -ErrorAction SilentlyContinue)) {
    Write-Error 'GH CLI não encontrado. Instale e autentique com `gh auth login` antes de executar este script.'
    exit 1
}

$flag = if ($Visibility -eq 'private') { '--private' } else { '--public' }

gh repo create $Name $flag --source . --remote origin --push
