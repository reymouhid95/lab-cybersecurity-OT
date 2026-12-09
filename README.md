# Lab OT — Usine générique

Lab Docker pédagogique pour les étudiants de **Master 2 Cybersécurité**.

Ce laboratoire propose une usine simplifiée permettant d’étudier :

- OpenPLC ;
- Modbus TCP ;
- OPC UA ;
- MQTT ;
- Mosquitto ;
- Zeek ;
- les journaux réseau ;
- la corrélation de protocoles ;
- la détection d’anomalies ;
- les limites de sécurité des protocoles OT.

## Objectifs

À la fin du TP, l’étudiant doit être capable de :

- identifier les fonctions des quatre services OT et de l’interface HMI ;
- lire les trois tags par Modbus ;
- consulter les mêmes données avec OPC UA ;
- observer les publications MQTT ;
- retrouver les communications dans Zeek ;
- distinguer commande, mesure et état ;
- construire une hypothèse à partir des journaux ;
- expliquer les limites d’une preuve réseau ;
- proposer une architecture OT plus sécurisée ;
- comparer les propriétés de Modbus, OPC UA et MQTT ;
- distinguer indisponibilité, panne, erreur de mesure et attaque.

## Architecture

```mermaid
flowchart LR
  O[OpenPLC<br/>172.20.0.10] -->|Modbus TCP| R[registre des tags]
  O -->|MQTT| M[Mosquitto<br/>172.20.0.30]
  P[Serveur OPC UA<br/>172.20.0.20] -->|lecture Modbus| O
  Z[Zeek<br/>172.20.0.40] -->|captures| N[usine-net]
  H[HMI / SCADA<br/>172.20.0.50] -->|API état / commande locale| O
  Z -->|volume de logs en lecture seule| H
  O --> N
  P --> N
  M --> N
  H --> N
```

Tous les services sont attachés au réseau Docker `usine-net`.

```text
Subnet : 172.20.0.0/24
```

## Prérequis

Docker Desktop ou Docker Engine, Docker Compose v2, 8 Go de RAM recommandés et accès local aux ports 502, 8080, 1883, 4840 et 8090.

```bash
docker info
docker compose version
```

## Vérification préalable

Avant le démarrage :

```bash
docker info
docker compose version
docker compose config
docker compose ps
```

Si les ports sont occupés, rechercher les processus avec `lsof`. Si un conteneur redémarre, consulter `docker compose logs SERVICE` puis `TROUBLESHOOTING.md`.

En cas d’échec réseau : vérifier que les services utilisent `usine-net`, que les adresses sont correctes et que Docker autorise les capacités de capture de Zeek.

## Démarrage rapide

```bash
./scripts/start.sh
./scripts/status.sh
./scripts/test.sh
```

L’interface HMI/SCADA est disponible sur [http://127.0.0.1:8090](http://127.0.0.1:8090). Elle affiche le niveau de la cuve simulée, l’état de la pompe, la disponibilité des services et les journaux OpenPLC, OPC UA, Mosquitto, HMI et Zeek. La commande de pompe agit uniquement sur le simulateur local. Le volume de logs partagé est monté en lecture seule dans la HMI. Les journaux Docker restent consultables avec `docker compose logs -f SERVICE`.

Les protocoles n’offrent pas tous une interface graphique propre : la HMI regroupe leurs états et leurs valeurs sur un seul poste. Les logs Docker de chaque conteneur restent accessibles avec `docker compose logs -f openplc|opcua|mqtt|zeek|hmi`.

Alternatives : `make start`, `make status`, `make test`.

## Conteneurs

| Conteneur | Adresse IP | Rôle |
|---|---:|---|
| openplc | 172.20.0.10 | Simulateur et Modbus |
| opcua | 172.20.0.20 | Serveur OPC UA |
| mqtt | 172.20.0.30 | Courtier Mosquitto |
| zeek | 172.20.0.40 | Capture réseau |
| hmi | 172.20.0.50 | Vue de supervision et consultation des journaux applicatifs et Zeek |

Ports hôtes : API `127.0.0.1:8080`, Modbus `127.0.0.1:502`, OPC UA `127.0.0.1:4840`, MQTT `127.0.0.1:1883`, HMI `127.0.0.1:8090`.

## OpenPLC et Modbus

OpenPLC expose `tank_level`, `flow_rate` et `pump_state` via Modbus TCP sur `127.0.0.1:502`.

| Tag | Registre | MQTT |
|---|---:|---|
| tank_level | 40001 | usine/tank_level |
| flow_rate | 40002 | usine/flow_rate |
| pump_state | 40003 | usine/pump_state |

```bash
curl http://127.0.0.1:8080/api/status
curl -X POST http://127.0.0.1:8080/api/control/pump -H 'Content-Type: application/json' -d '{"pump_state":1}'
```

## OPC UA

Endpoint : `opc.tcp://127.0.0.1:4840/usine`. Les trois tags sont lus depuis Modbus et exposés sous l’objet `Usine`. L’authentification est désactivée dans le TP initial. `source_status` indique si la source Modbus est disponible.

## MQTT

S’abonner aux trois tags :

```bash
mosquitto_sub -h 127.0.0.1 -p 1883 -t 'usine/#'
```

Topics : `usine/tank_level`, `usine/flow_rate`, `usine/pump_state`. MQTT est clair et sans authentification dans la configuration initiale.

## Analyse avec Zeek

```bash
make shell SERVICE=zeek
make capture
docker compose exec zeek ls -lh /logs
docker compose exec zeek cat /logs/conn.log
docker compose exec zeek cat /logs/modbus.log
docker compose exec zeek cat /logs/mqtt.log
```

Zeek produit `conn.log`, `modbus.log` et `mqtt.log`. Une capture de 60 secondes est écrite dans `/logs/capture_YYYYMMDD_HHMMSS.pcap` avec une limite prévue de 100 Mo. OPC UA n’a pas de parseur natif : ses sessions apparaissent dans `conn.log`.

## Exercices Master 2

### Exercice 1 — Baseline

Construisez une référence normale du lab : valeurs Modbus, publications MQTT, variables OPC UA, connexions Zeek, horaires, fréquences et variations légitimes. Expliquez pourquoi chaque observation existe.

### Exercice 2 — Comparaison des protocoles

Produisez un tableau argumenté comparant Modbus, OPC UA et MQTT : communication, étendue OT, données, authentification, intégrité, confidentialité, découverte, temps réel, détection réseau, vulnérabilité principale et contrôle recommandé.

Questions :

- qui authentifie l’émetteur d’une commande ;
- quelle valeur est correcte alors que le protocole la transporte ;
- OPC UA remplace-t-il une preuve réseau ;
- quel protocole est le plus facile à interroger ;
- quel protocole est le plus difficile à analyser avec Zeek.

### Exercice 3 — Détection d’anomalies Zeek

Analysez au moins trois scénarios : variation fréquente de `pump_state`, valeur Modbus hors plage, changement MQTT sans changement Modbus, trafic supérieur à la baseline, délai anormal, valeur constante ou coupure-reprise brusque.

Livrable : baseline, hypothèse, preuve, contre-hypothèse, règle proposée, seuil, faux positifs, données manquantes, niveau de confiance et recommandation.

### Exercice 4 — Architecture sécurisée

Concevez une architecture alternative de quatre conteneurs maximum sans Cloud ni Kubernetes.

Expliquez : segmentation, flux autorisés, chiffrement, authentification, contrôle des écritures, collecte Zeek, journalisation, récupération, gestion des clés et réponse aux incidents.

Déduisez les compromis entre disponibilité, intégrité, confidentialité, performance et capacité de détection.

## Limites du lab

Le laboratoire ne simule pas :

- un processus industriel physique ;
- des capteurs matériels ;
- des actionneurs réels ;
- un contrôleur OpenPLC officiel ;
- OpenModelica ;
- FMI ou FMU ;
- FUXA ;
- Grafana ;
- InfluxDB ;
- Telegraf ;
- Kubernetes ;
- une usine réelle ;
- un système Safety ;
- une redondance industrielle ;
- un pare-feu multicouche ;
- une PKI complète ;
- une authentification industrielle complète ;
- toutes les versions OPC UA ;
- toutes les causes de panne réseau ;
- une latence industrielle réaliste ;
- un modèle de menace complet ;
- une qualification industrielle ;
- une certification de détection.

Une preuve dans les journaux doit être séparée d’une inférence ou d’une hypothèse.

Consulter `SECURITY.md` pour les restrictions complètes.

## Arrêt et remise à zéro

Arrêter les conteneurs :

```bash
make stop
```

Afficher les journaux :

```bash
make logs
make logs SERVICE=zeek
```

Supprimer conteneurs et volumes :

```bash
make reset
```

Réinitialisation automatique :

```bash
make reset-yes
```

Afficher la version :

```bash
make version
```

Afficher le changelog :

```bash
make changelog
```

## Lab étendu

Ce dépôt héberge aussi le cours **LNG Carrier Virtual Engineering Lab** (documentation dans `docs/`, site MkDocs via `./labctl docs build`). Sa pile technique est décrite dans `docker-compose.original.yml` et `compose.production.yml` ; elle n'est pas démarrée par `./scripts/start.sh`.

Le cours couvre le déchargement Cargo, la gestion électrique avec un **dynamic two-generator teaching model**, et la propulsion avec un modèle de lubrification préalable (**dynamic pre-lube**), ainsi que l'HMI, les alarmes, l'historian et l'analyse de paquets.

## Documentation associée

- `ARCHITECTURE.md` : architecture détaillée ;
- `SECURITY.md` : limites et restrictions ;
- `TROUBLESHOOTING.md` : diagnostic ;
- `CHANGELOG.md` : modifications ;
- `CONTRIBUTING.md` : contributions ;
- `openplc/README.md` : conteneur OpenPLC ;
- `scripts/README.md` : scripts ;
- `mqtt/mosquitto.conf` : configuration MQTT ;
- `zeek/local.zeek` : configuration Zeek.
