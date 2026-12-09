#!/bin/sh

set -eu

COMPOSE_PROJECT_ROOT="$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)"
cd "$COMPOSE_PROJECT_ROOT"

if [ ! -f .env ]; then
    echo "[INFO] Aucun fichier .env : création des identifiants locaux (valeurs aléatoires, jamais imprimées)."
    ./labctl setup
fi

if ! docker info >/dev/null 2>&1; then
    echo "[ERREUR] Docker ne semble pas démarré." >&2
    exit 1
fi

echo "=== Conteneurs ==="
docker compose ps

echo
echo "=== Adresses attendues ==="
printf "openplc : 172.20.0.10\n"
printf "opcua   : 172.20.0.20\n"
printf "mqtt    : 172.20.0.30\n"
printf "zeek    : partage le namespace réseau OpenPLC (172.20.0.10)\n"
printf "hmi     : 172.20.0.50\n"

echo
echo "=== Ports hôtes ==="
printf "API OpenPLC : http://127.0.0.1:8080\n"
printf "Modbus      : 127.0.0.1:502\n"
printf "OPC UA      : 127.0.0.1:4840\n"
printf "MQTT        : 127.0.0.1:1883\n"
printf "HMI         : http://127.0.0.1:8090\n"
