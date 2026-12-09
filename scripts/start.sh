#!/bin/sh

set -eu

COMPOSE_PROJECT_ROOT="$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)"
cd "$COMPOSE_PROJECT_ROOT"

if [ ! -f .env ]; then
    echo "[INFO] Aucun fichier .env : création des identifiants locaux (valeurs aléatoires, jamais imprimées)."
    ./labctl setup
fi

if ! command -v docker >/dev/null 2>&1; then
    echo "[ERREUR] Docker n'est pas installé ou absent du PATH." >&2
    exit 1
fi

if ! docker info >/dev/null 2>&1; then
    echo "[ERREUR] Docker ne semble pas démarré." >&2
    exit 1
fi

if ! docker compose version >/dev/null 2>&1; then
    echo "[ERREUR] Docker Compose v2 n'est pas disponible." >&2
    exit 1
fi

if [ ! -f docker-compose.yml ]; then
    echo "[ERREUR] docker-compose.yml est introuvable." >&2
    exit 1
fi

echo "[INFO] Construction et démarrage du lab..."
docker compose up -d --build

service_running() {
    service=$1

    if docker compose ps --format json "$service" 2>/dev/null | grep -qi '"running"'; then
        return 0
    fi

    if docker compose ps --status running 2>/dev/null | grep -Eq "^[[:alnum:]_.-]+[[:space:]]+${service}[[:space:]]"; then
        return 0
    fi

    return 1
}

echo "[INFO] Attente des conteneurs..."
timeout_seconds=90
elapsed=0

while [ "$elapsed" -lt "$timeout_seconds" ]; do
    if service_running openplc && service_running opcua && service_running mqtt && service_running zeek && service_running hmi; then
        echo "[OK] Les cinq conteneurs sont démarrés."
        break
    fi

    sleep 2
    elapsed=$((elapsed + 2))
done

if [ "$elapsed" -ge "$timeout_seconds" ]; then
    echo "[ERREUR] Timeout pendant le démarrage." >&2
    docker compose ps
    docker compose logs --tail=100
    exit 1
fi

echo "[INFO] Modbus : 127.0.0.1:502"
echo "[INFO] OPC UA : 127.0.0.1:4840"
echo "[INFO] MQTT   : 127.0.0.1:1883"
echo "[INFO] API    : 127.0.0.1:8080"
echo "[INFO] HMI    : http://127.0.0.1:8090"
echo "[INFO] Utilisez ./scripts/test.sh pour vérifier le lab."
