param(
    [string]$Repo = ''
)

Write-Host "Validando execução de workflows no GitHub (requer GH CLI autenticado)"

if (-not (Get-Command gh -ErrorAction SilentlyContinue)) {
    Write-Error "GH CLI não encontrado. Rode 'gh auth login' antes."; exit 1
}

if (-not $Repo) {
    $origin = git config --get remote.origin.url 2>$null
    if (-not $origin) {
        Write-Error "Origin remoto não configurado. Crie o repositório remoto e faça push primeiro."; exit 2
    }
    if ($origin -match 'github.com[:/]+([^/]+)/([^.]+)(\.git)?$') {
        $Repo = "$($matches[1])/$($matches[2])"
    } else {
        Write-Error "Não foi possível parsear origin: $origin"; exit 3
    }
}

Write-Host "Repositório: $Repo"

$run = gh run list --repo $Repo --limit 1 --json databaseId --jq '.[0].databaseId' 2>$null
if (-not $run) { Write-Error "Nenhuma execução de workflow encontrada para $Repo"; exit 4 }

Write-Host "Última run id: $run"

New-Item -ItemType Directory -Force -Path .github\workflow-artifacts | Out-Null

try {
    gh run download $run --repo $Repo -n checklist -D .github\workflow-artifacts | Out-Null
    Write-Host "Artifact baixado em .github\workflow-artifacts"
    $artifactPath = Join-Path -Path '.github\workflow-artifacts' -ChildPath 'CHECKLIST.md'
    if (Test-Path $artifactPath) {
        Copy-Item $artifactPath -Destination 'CHECKLIST.md' -Force
        Write-Host "CHECKLIST.md atualizado com versão do CI"
    } else {
        Write-Host "Artifact baixado mas sem CHECKLIST.md dentro. Confira artefatos disponíveis."
    }
} catch {
    Write-Host "Artifact 'checklist' não encontrado para run $run"
}

Write-Host "Validação completa. Verifique .github/workflow-artifacts para detalhes." 
