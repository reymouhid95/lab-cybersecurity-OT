# Architecture du lab OT générique

## Objectif

Ce laboratoire propose une usine générique simulée pour des étudiants de Master 2 Cybersécurité.

## Conteneurs

| Conteneur | Adresse IP | Fonction |
|---|---:|---|
| openplc | 172.20.0.10 | Simulation des tags et serveur Modbus |
| opcua | 172.20.0.20 | Serveur OPC UA |
| mqtt | 172.20.0.30 | Courtier Mosquitto |
| zeek | Namespace réseau OpenPLC (`172.20.0.10`) | Sidecar de capture des échanges OpenPLC |

## Réseau

Les services OT et la HMI utilisent `usine-net` :

```text
Subnet : 172.20.0.0/24
Gateway Docker : 172.20.0.1
```

Zeek partage le namespace réseau d'OpenPLC afin d'observer les paquets qui entrent ou sortent de son interface. Il n'a pas d'adresse IP séparée.

## Ports

| Service | Port interne | Port hôte |
|---|---:|---:|
| API OpenPLC | 8080 | 127.0.0.1:8080 |
| Modbus | 502 | 127.0.0.1:502 |
| OPC UA | 4840 | 127.0.0.1:4840 |
| MQTT | 1883 | 127.0.0.1:1883 |
| MQTT TLS | 8883 | Optionnel |

## Tags

| Tag | Modbus | OPC UA | MQTT |
|---|---|---|---|
| tank_level | 40001 | Usine/tank_level | usine/tank_level |
| flow_rate | 40002 | Usine/flow_rate | usine/flow_rate |
| pump_state | 40003 | Usine/pump_state | usine/pump_state |

## Flux Modbus

```mermaid
flowchart LR
  S[simulateur Python] --> R[registre Modbus]
  C[client Modbus] -->|lecture/écriture| R
  R -->|valeur| C
```

## Flux OPC UA

```mermaid
flowchart LR
  O[simulateur Python] -->|lecture Modbus| P[serveur OPC UA]
  C[client OPC UA] -->|browse/read| P
  P -->|variables| C
```

## Flux MQTT

```mermaid
flowchart LR
  S[simulateur Python] -->|publish| M[Mosquitto]
  M -->|usine/tank_level| A[abonné]
  M -->|usine/flow_rate| A
  M -->|usine/pump_state| A
```

## Capture Zeek

```mermaid
flowchart LR
  O[openplc interface] --> Z[Zeek sidecar]
  Z --> C[conn.log]
  Z --> D[modbus.log]
  Z --> Q[mqtt_publish.log]
  Z --> V[/volume zeek-logs/]
```

## Communications

Les services communiquent par leurs noms DNS : `openplc`, `opcua` et `mqtt`. Zeek partage le réseau d'OpenPLC et n'a pas de nom ou d'adresse réseau indépendante pour recevoir du trafic applicatif.

## OPC UA

AsyncUA lit les valeurs depuis les registres Modbus toutes les secondes. Lors d’une perte de Modbus, les dernières valeurs restent exposées et des reconnexions sont tentées.

## MQTT

Paho MQTT publie les trois valeurs toutes les secondes. MQTT 3.1.1, QoS 0, rétention désactivée, authentification désactivée et TLS désactivé au démarrage.

## Zeek

Zeek surveille `eth0` dans le namespace réseau d'OpenPLC, ignore les checksums incorrects de l'offload Docker avec `-C`, puis produit `conn.log`, `modbus.log` et les journaux MQTT dédiés comme `mqtt_publish.log`. Le point de capture ne couvre pas tout le réseau Docker. OPC UA n'est pas décodé dans un log applicatif natif.

## Volumes

| Volume | Usage |
|---|---|
| openplc-data | données du simulateur |
| mosquitto-data | données Mosquitto |
| mosquitto-log | journal Mosquitto |
| zeek-logs | logs et captures Zeek |
