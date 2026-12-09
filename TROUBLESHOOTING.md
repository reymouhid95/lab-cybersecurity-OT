# Dépannage

## Vérifier Docker

```bash
docker info
```

Démarrer Docker Desktop si la commande échoue, puis attendre l’état prêt.

## Vérifier Docker Compose

```bash
docker compose version
```

Une version Compose v2 doit être affichée.

## Vérifier les conteneurs

```bash
docker compose ps
```

Les quatre services `openplc`, `opcua`, `mqtt` et `zeek` doivent être démarrés.

## Aucun service ne démarre

```bash
docker compose config
docker compose build
docker compose up -d
docker compose ps
```

## Port occupé

```bash
lsof -nP -iTCP:502 -sTCP:LISTEN
lsof -nP -iTCP:4840 -sTCP:LISTEN
lsof -nP -iTCP:1883 -sTCP:LISTEN
lsof -nP -iTCP:8080 -sTCP:LISTEN
```

Arrêter le processus occupant le port ou modifier le mapping hôte.

## OpenPLC inaccessible

```bash
docker compose logs openplc
curl http://127.0.0.1:8080/health
```

## OPC UA inaccessible

```bash
docker compose logs opcua
nc -vz 127.0.0.1 4840
```

Vérifier aussi que OpenPLC répond sur le port 502.

## MQTT inaccessible

```bash
docker compose logs mqtt
nc -vz 127.0.0.1 1883
mosquitto_sub -h 127.0.0.1 -p 1883 -t 'usine/#'
```

## Aucun log Zeek

```bash
docker compose logs zeek
docker compose exec zeek /bin/sh
ls -la /logs
```

Générer du trafic puis vérifier `conn.log`, `modbus.log` et `mqtt_publish.log`.

## Mémoire insuffisante

Fermer les applications lourdes, arrêter les machines virtuelles inutiles et inspecter l’usage :

```bash
docker stats
```

## Réinitialisation

```bash
make reset
make reset-yes
```

## Retour à la branche originale

```bash
git switch main
git status
```
