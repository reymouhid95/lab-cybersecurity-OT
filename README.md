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

## État du projet

### Au 9 décembre 2026, avant la session de reprise

Le dépôt était dans un état intermédiaire, consécutif au commit `lab1` (8 décembre) qui avait recentré le laboratoire sur l'usine générique :

| Domaine | État constaté |
|---|---|
| `docker-compose.yml` | 5 conteneurs M2 (`openplc`, `opcua`, `mqtt`, `zeek`, `hmi`) au lieu des 26 services du navire, conservés dans `docker-compose.original.yml` |
| Tests | **12 échecs sur 153** : les contrats exigeaient encore la pile navire dans `docker-compose.yml` |
| Gates qualité | `quality_gate` en échec (pins OpenPLC `v4.1.9` et FUXA `1.3.4` absents) et `release_gate` en échec (26 services / 7 réseaux déclarés, 5 services / 1 réseau réels) |
| Documentation | `README.md` et `Makefile` décrivaient l'usine M2 ; `START-HERE.md`, `docs/index.md` et `docs/04-build/first-run.md` décrivaient le navire et `./labctl build` |
| `.gitignore` | les règles `evidence/*`, `historian/generated/*.conf`, état applicatif FUXA, artefacts FMU et `backups/` avaient été supprimées |
| Exécution | le lab démarrait, mais le callback `on_disconnect` de paho-mqtt 2.x prenait 4 arguments au lieu de 5 : le thread MQTT mourait à la première reconnexion et `usine/#` ne recevait plus rien alors que `/health` répondait toujours 200 |
| `./labctl` | `build`, `smoke`, `commission` et `demo` ciblent des services absents du fichier Compose courant |

### Ce qui a été fait le 9 décembre 2026

| # | Action | Résultat |
|---|---|---|
| 1 | Correction des callbacks MQTT dans `openplc/simulator.py` + 3 tests de non-régression, dont un qui rejoue le dispatch réel de paho | commit `5f22c17` |
| 2 | Création du dépôt `reymouhid95/lab-cybersecurity-OT` et poussée de l'historique complet | `Lemar00/lab-cybersecurity-OT` intact (horodatage de poussée inchangé) |
| 3 | Fermeture des 9 PR Dependabot ouvertes automatiquement à la création du dépôt | 0 PR ouverte |
| 4 | Normalisation de l'auteur des commits | rebase sur `e65b68f` sans réécrire le commit `lab1` |
| 5 | Reciblage des 8 contrats navire sur `docker-compose.original.yml` + `network/fidelity-contract.json` | 12 → 0 test en échec |
| 6 | Réparation du `.gitignore` (evidence, historian, FUXA, FMU, backups, sqlite) | 2 tests réparés |
| 7 | Alignement de `README.md`, `START-HERE.md`, `docs/index.md`, `docs/start-here.md` et `docs/04-build/first-run.md` sur le lab réellement déployable | `mkdocs build --strict` PASS |
| 8 | Ajout du contrat du lab M2 (`tests/test_m2_lab_contract.py`) : services, réseau, adresses fixes, ports en boucle locale, `cap_drop`, healthchecks | commit `63c8dea` |
| 9 | Fusion fast-forward sur `main` et suppression des branches de travail | `main` = `ce50183`, seule branche distante |
| 10 | Validation en conditions réelles, 11 étapes, dont le test de déconnexion MQTT | voir « Résultats mesurés » |
| 11 | Fusion des deux piles : les 26 services navire sont revenus dans `docker-compose.yml` derrière le profil `vessel`, `docker-compose.original.yml` supprimé, contrats re-ciblés sur le fichier unique | `docker compose config` ne montre que les 5 services M2, `--profile vessel` en montre 22, les 9 outils restent sur le profil `tools` |

### Résultats mesurés

| Contrôle | Résultat |
|---|---|
| `python3 -m pytest -q` | **159 tests, 0 échec** (départ : 12 échecs / 153 tests) |
| Gates (`traceability`, `quality`, `deep_review`, `research`, `pedagogy`, `release`) | **6/6 PASS** |
| `mkdocs build --strict`, tests Node (20), `bash -n labctl` | PASS |
| CI GitHub (`.github/workflows/quality.yml`) | **verte sur `main`** : 3 jobs, 24 étapes |
| Lab en conditions réelles | 5 conteneurs `healthy`, `Traceback = 0` dans les logs openplc, `MQTT déconnecté` puis `MQTT connecté` après `docker compose restart mqtt`, publications `usine/*` reprises |

### Sujets ouverts

1. **Langue** : ce README, `ARCHITECTURE.md`, `SECURITY.md`, `TROUBLESHOOTING.md`, `CHANGELOG.md` et `CONTRIBUTING.md` sont en français ; la documentation du cours (`docs/**`, `DEPENDENCIES.md`, `RELEASE-READINESS.md`) reste en anglais. **Traduction du cours en français en cours.**
2. ~~Commandes `./labctl` de la pile navire~~ : **résolu par la fusion** — `build`, `smoke`, `commission` et `demo` ciblent à nouveau des services présents dans `docker-compose.yml`.
3. **Branche `cours-m2`** : citée dans `CHANGELOG.md` et `CONTRIBUTING.md` mais absente du dépôt ; le travail M2 vit sur `main`. Décision : ne pas la créer.

## Architecture

```mermaid
flowchart LR
  O[OpenPLC<br/>172.20.0.10] -->|Modbus TCP| R[registre des tags]
  O -->|MQTT| M[Mosquitto<br/>172.20.0.30]
  P[Serveur OPC UA<br/>172.20.0.20] -->|lecture Modbus| O
  O -. namespace réseau partagé .- Z[Zeek sidecar]
  H[HMI / SCADA<br/>172.20.0.50] -->|API état / commande locale| O
  Z -->|volume de logs en lecture seule| H
  O --> N[usine-net<br/>172.20.0.0/24]
  P --> N
  M --> N
  H --> N
```

Les services OT et la HMI sont attachés au réseau Docker `usine-net`. Zeek partage le namespace réseau d'OpenPLC pour capturer ses échanges entrants et sortants ; il n'a donc pas d'adresse IP séparée.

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

Au premier lancement, un fichier `.env` est créé automatiquement (identifiants locaux aléatoires, mode `0600`, valeurs jamais imprimées). La pile navire, présente dans le même fichier Compose derrière le profil `vessel`, exige en effet des valeurs explicites pour ses services d'historian.

Par défaut le lab est **ouvert** : les exercices d'attaque en dépendent. Pour protéger les commandes, renseigne `API_TOKEN` et `HMI_PASSWORD` dans `.env` — voir `SECURITY.md`, section « Accès et rôles ».

L’interface HMI/SCADA est disponible sur [http://127.0.0.1:8090](http://127.0.0.1:8090). Elle affiche le niveau de la cuve simulée, l’état de la pompe, la disponibilité des services et les journaux OpenPLC, OPC UA, Mosquitto, HMI et Zeek. La commande de pompe agit uniquement sur le simulateur local. Le volume de logs partagé est monté en lecture seule dans la HMI. Les journaux Docker restent consultables avec `docker compose logs -f SERVICE`.

Les protocoles n’offrent pas tous une interface graphique propre : la HMI regroupe leurs états et leurs valeurs sur un seul poste. Les logs Docker de chaque conteneur restent accessibles avec `docker compose logs -f openplc|opcua|mqtt|zeek|hmi`.

Alternatives : `make start`, `make status`, `make test`.

## Conteneurs

| Conteneur | Adresse IP | Rôle |
|---|---:|---|
| openplc | 172.20.0.10 | Simulateur et Modbus |
| opcua | 172.20.0.20 | Serveur OPC UA |
| mqtt | 172.20.0.30 | Courtier Mosquitto |
| zeek | namespace réseau OpenPLC (`172.20.0.10`) | Analyse du trafic entrant/sortant d'OpenPLC |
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
docker compose exec zeek cat /logs/mqtt_publish.log
```

Zeek partage l'interface réseau d'OpenPLC afin d'observer le trafic Modbus et MQTT qui entre ou sort de ce service. Il ignore les checksums incorrects dus à l'offload réseau de Docker Desktop (`-C`). Zeek 8 sépare les traces MQTT en fichiers tels que `mqtt_publish.log`, `mqtt_connect.log` et `mqtt_subscribe.log`. Le point de capture observe les flux vers et depuis OpenPLC ; il ne constitue pas une capture de tout le réseau Docker. OPC UA n'a pas de parseur natif : les sessions traversant OpenPLC apparaissent dans `conn.log`. Une capture de 60 secondes est écrite dans `/logs/capture_YYYYMMDD_HHMMSS.pcap` avec une limite prévue de 100 Mo.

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

Ce dépôt héberge aussi le cours **LNG Carrier Virtual Engineering Lab** (documentation dans `docs/`, site MkDocs via `./labctl docs build`). Ses services vivent dans le même `docker-compose.yml`, derrière le profil `vessel` : `./scripts/start.sh` démarre le seul lab M2, `./labctl up` démarre tout.

Le cours couvre le déchargement Cargo, la gestion électrique avec un **dynamic two-generator teaching model**, et la propulsion avec un modèle de lubrification préalable (**dynamic pre-lube**), ainsi que l'HMI, les alarmes, l'historian et l'analyse de paquets.

## Documentation associée

- `START-HERE.md` : parcours de la première session (lab M2 puis cours étendu) ;
- `ARCHITECTURE.md` : architecture détaillée ;
- `SECURITY.md` : limites et restrictions ;
- `TROUBLESHOOTING.md` : diagnostic ;
- `CHANGELOG.md` : modifications ;
- `CONTRIBUTING.md` : contributions et conventions de langue ;
- `docs/` : cours complet (site MkDocs, `./labctl docs build`) ;
- `openplc/README.md` : conteneur OpenPLC ;
- `scripts/README.md` : scripts ;
- `mqtt/mosquitto.conf` : configuration MQTT ;
- `zeek/local.zeek` : configuration Zeek.

## Dépôt et intégration continue

- Dépôt courant : `https://github.com/reymouhid95/lab-cybersecurity-OT`, branche unique `main`.
- Source historique : `https://github.com/Lemar00/lab-cybersecurity-OT`, configurée en local sous le nom `lemar00-upstream` (lecture seule).
- CI : `.github/workflows/quality.yml` exécute pytest, les six gates statiques, les tests Node, `bash -n` sur les scripts, `mkdocs build --strict`, le site de cours isolé et le conteneur du portail.
