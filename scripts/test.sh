#!/bin/sh

set -eu

COMPOSE_PROJECT_ROOT="$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)"
cd "$COMPOSE_PROJECT_ROOT"

if [ ! -f .env ]; then
    echo "[INFO] Aucun fichier .env : création des identifiants locaux (valeurs aléatoires, jamais imprimées)."
    ./labctl setup
fi

failures=0
warnings=0

if command -v nc >/dev/null 2>&1; then
    tcp_probe_method="nc"
elif command -v curl >/dev/null 2>&1; then
    tcp_probe_method="curl"
else
    tcp_probe_method="none"
fi

check_tcp() {
    name=$1
    host=$2
    port=$3

    case "$tcp_probe_method" in
        nc)
            if nc -z -w 2 "$host" "$port" >/dev/null 2>&1; then
                printf "[OK] %-35s %s:%s\n" "$name" "$host" "$port"
            else
                printf "[ERREUR] %-31s %s:%s\n" "$name" "$host" "$port"
                failures=$((failures + 1))
            fi
            ;;
        curl)
            if curl --silent --connect-timeout 2 --max-time 3 "telnet://$host:$port" >/dev/null 2>&1; then
                printf "[OK] %-35s %s:%s\n" "$name" "$host" "$port"
            else
                printf "[ERREUR] %-31s %s:%s\n" "$name" "$host" "$port"
                failures=$((failures + 1))
            fi
            ;;
        none)
            printf "[AVERTISSEMENT] %-27s nc/curl indisponibles : %s:%s\n" "$name" "$host" "$port"
            warnings=$((warnings + 1))
            ;;
    esac
}

check_container() {
    name=$1
    if docker compose ps --status running "$name" 2>/dev/null | grep -q "$name"; then
        printf "[OK] %-35s conteneur démarré\n" "$name"
    else
        printf "[ERREUR] %-31s conteneur absent\n" "$name"
        failures=$((failures + 1))
    fi
}

check_http() {
    name=$1
    url=$2

    if curl -fsS --max-time 3 "$url" >/dev/null 2>&1; then
        printf "[OK] %-35s %s\n" "$name" "$url"
    else
        printf "[ERREUR] %-31s %s\n" "$name" "$url"
        failures=$((failures + 1))
    fi
}

check_python_socket() {
    name=$1
    host=$2
    port=$3

    if docker compose exec -T openplc python -c "import socket; s=socket.socket(); s.settimeout(2); s.connect(('$host',$port)); s.close()" >/dev/null 2>&1; then
        printf "[OK] %-35s openplc -> %s:%s\n" "$name" "$host" "$port"
    else
        printf "[ERREUR] %-31s openplc -> %s:%s\n" "$name" "$host" "$port"
        failures=$((failures + 1))
    fi
}

echo "=== Vérification Docker ==="
if ! docker info >/dev/null 2>&1; then
    echo "[ERREUR] Docker ne répond pas."
    exit 1
fi
echo "[OK] Docker accessible"

echo
echo "=== Vérification des conteneurs ==="
check_container openplc
check_container opcua
check_container mqtt
check_container zeek
check_container hmi

echo
echo "=== Vérification des ports hôtes ==="
check_tcp "API OpenPLC" "127.0.0.1" "8080"
check_tcp "Modbus TCP" "127.0.0.1" "502"
check_tcp "OPC UA" "127.0.0.1" "4840"
check_tcp "MQTT" "127.0.0.1" "1883"
check_tcp "HMI / SCADA" "127.0.0.1" "8090"

if command -v curl >/dev/null 2>&1; then
    check_http "Healthcheck API OpenPLC" "http://127.0.0.1:8080/health"
    check_http "Healthcheck HMI" "http://127.0.0.1:8090/health"
else
    printf "[AVERTISSEMENT] curl indisponible : healthcheck HTTP non testé\n"
    warnings=$((warnings + 1))
fi

echo
echo "=== Vérification du réseau interne ==="
check_python_socket "Connectivité OPC UA" "172.20.0.20" "4840"
check_python_socket "Connectivité MQTT" "172.20.0.30" "1883"

echo
if [ "$warnings" -gt 0 ]; then
    printf "[AVERTISSEMENT] %s vérification(s) non disponible(s).\n" "$warnings"
fi

if [ "$failures" -ne 0 ]; then
    echo "[ERREUR] $failures test(s) en échec."
    exit 1
fi

echo "[OK] Tous les tests disponibles ont réussi."
