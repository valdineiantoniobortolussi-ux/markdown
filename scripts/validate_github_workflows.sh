#!/usr/bin/env bash
set -euo pipefail

echo "Validando execução de workflows no GitHub (requer GH CLI autenticado)"

ORIGIN=$(git config --get remote.origin.url || true)
if [ -z "$ORIGIN" ]; then
  echo "Origin remoto não configurado. Crie o repositório remoto e faça push primeiro." >&2
  exit 2
fi

# Extrai owner/repo de URLs como git@github.com:owner/repo.git ou https://github.com/owner/repo.git
if [[ "$ORIGIN" =~ github.com[:/]+([^/]+)/([^.]+)(\.git)?$ ]]; then
  OWNER=${BASH_REMATCH[1]}
  REPO=${BASH_REMATCH[2]}
else
  echo "Não foi possível parsear origin: $ORIGIN" >&2
  exit 3
fi

FULL="$OWNER/$REPO"
echo "Repositório detectado: $FULL"

if ! command -v gh >/dev/null 2>&1; then
  echo "GH CLI não encontrado. Rode 'gh auth login' antes." >&2
  exit 4
fi

RUN_ID=$(gh run list --repo "$FULL" --limit 1 --json databaseId --jq '.[0].databaseId' || true)
if [ -z "$RUN_ID" ] || [ "$RUN_ID" = "null" ]; then
  echo "Nenhuma execução de workflow encontrada para $FULL" >&2
  exit 5
fi

echo "Última run id: $RUN_ID"

mkdir -p .github/workflow-artifacts
echo "Baixando artifact 'checklist' (se existir)"
if gh run download "$RUN_ID" --repo "$FULL" -n checklist -D .github/workflow-artifacts 2>/dev/null; then
  echo "Artifact baixado em .github/workflow-artifacts"
  if [ -f .github/workflow-artifacts/CHECKLIST.md ]; then
    echo "Substituindo CHECKLIST.md local pelo artifact remoto"
    cp .github/workflow-artifacts/CHECKLIST.md CHECKLIST.md
    echo "CHECKLIST.md atualizado com versão do CI"
  else
    echo "Artifact baixado mas sem CHECKLIST.md dentro. Confira artefatos disponíveis." >&2
  fi
else
  echo "Artifact 'checklist' não encontrado para run $RUN_ID" >&2
fi

echo "Validação completa. Verifique .github/workflow-artifacts para detalhes." 
