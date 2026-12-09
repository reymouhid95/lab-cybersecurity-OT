#!/bin/sh

set -eu

COMPOSE_PROJECT_ROOT="$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)"
cd "$COMPOSE_PROJECT_ROOT"

if [ ! -f .env ]; then
    echo "[INFO] Aucun fichier .env : création des identifiants locaux (valeurs aléatoires, jamais imprimées)."
    ./labctl setup
fi

duration="${ZEEK_CAPTURE_SECONDS:-60}"
size_mb="${ZEEK_CAPTURE_SIZE_MB:-100}"
timestamp=$(date '+%Y%m%d_%H%M%S')
output="/logs/capture_${timestamp}.pcap"

echo "[INFO] Capture Zeek pendant ${duration}s."
echo "[INFO] Taille maximale prévue : ${size_mb} Mo."
echo "[INFO] Fichier : ${output}"

set +e
docker compose exec -T zeek /bin/sh -c "
    if command -v tcpdump >/dev/null 2>&1; then
        timeout ${duration}s tcpdump -Z root \\
            -i eth0 \\
            -C ${size_mb} \\
            -W 1 \\
            -w '${output}' \\
            'net 172.20.0.0/24'
    else
        echo '[ERREUR] tcpdump est absent dans le conteneur Zeek.' >&2
        exit 1
    fi
"
status=$?
set -e

if [ "$status" -ne 0 ] && [ "$status" -ne 124 ]; then
    echo "[ERREUR] Échec de la capture (code $status)." >&2
    exit "$status"
fi

echo "[OK] Capture terminée."
