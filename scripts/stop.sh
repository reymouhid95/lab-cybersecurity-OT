#!/bin/sh

set -eu

COMPOSE_PROJECT_ROOT="$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)"
cd "$COMPOSE_PROJECT_ROOT"

if [ ! -f .env ]; then
    echo "[INFO] Aucun fichier .env : création des identifiants locaux (valeurs aléatoires, jamais imprimées)."
    ./labctl setup
fi

if ! command -v docker >/dev/null 2>&1; then
    echo "[ERREUR] Docker n'est pas installé." >&2
    exit 1
fi

if ! docker info >/dev/null 2>&1; then
    echo "[ERREUR] Docker ne semble pas démarré." >&2
    exit 1
fi

echo "[INFO] Arrêt des conteneurs..."
docker compose down --remove-orphans
echo "[OK] Lab arrêté."
