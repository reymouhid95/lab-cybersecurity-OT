# Visite complète du lab logiciel

## Règle visuelle de cette visite

À chaque étape, capture la **preuve réelle en cours d'exécution** : état du processus → paquet Modbus → balise en ligne du PLC → navigateur OPC UA → FUXA → Grafana/Influx → Zeek. Ces captures d'écran deviennent les visuels du cours pour ce chapitre.

C'est le chemin de construction pratique principal.

Complète d'abord la [mise en route](first-run.md), incluant le checkout des sources et les identifiants.
La [première investigation Cargo](../06-scenarios/first-cargo-investigation.md)
fournit l'explication registre par registre et l'exemple de paquet pour les étapes 3 à 4.

Ne saute pas directement de `docker compose up` aux scénarios de cybersécurité. Mets en service une couche à la fois.

Pour une exécution d'acceptation de publication, commence par `./labctl commission start` et conserve le répertoire d'exécution imprimé. L'orchestrateur exécute les commandes de cette visite tout en conservant les journaux, la provenance et les hachages ; ce chapitre explique ce que chaque étape signifie. Voir `commissioning-orchestrator.md`.

## 0 — Prérequis

Installe :

- Docker Engine / Docker Desktop
- Docker Compose v2
- OpenPLC Editor
- Wireshark
- Python 3.10+

Vérifie les prérequis locaux :

```bash
./labctl doctor
```

## 1 — Compiler les modèles dynamiques

```bash
docker compose run --rm modelica-builder
```

Le volume FMU partagé reçoit :

```text
cargo_plant.fmu
pms_plant.fmu
propulsion_plant.fmu
```

OpenModelica exporte des modèles FMI Co-Simulation. Les équations du modèle restent visibles sous `plant/modelica/`.

## 2 — Démarrer les modèles de processus, les E/S et le couplage inter-systèmes

```bash
./labctl build
```

Ouvre :

```text
http://127.0.0.1:8500
```

Vérifie :

```bash
curl http://127.0.0.1:8100/state
curl http://127.0.0.1:8200/state
curl http://127.0.0.1:8300/state
curl http://127.0.0.1:8600/state
```

À ce stade, l'environnement est :

```text
physics models
+ Modbus software I/O
+ explicit cross-system coupling
+ alarm chronology
```

La boucle PLC n'est pas encore mise en service.

## 3 — Prouver d'abord la couche processus/E/S

Exécute chaque exercice de mise en service directe :

```bash
./labctl demo pms
./labctl demo cargo
./labctl demo propulsion
```

Ces exercices contournent intentionnellement OpenPLC.

Exécute d'abord PMS : le Vessel Coordinator par défaut fournit l'alimentation de la pompe Cargo depuis
le bus PMS. Vérifie `links.cargoPowerAvailable=true` sur le point d'accès `/state` du coordinateur
avant d'attendre un flux Cargo.

Puis exécute l'exercice inter-systèmes :

```bash
./labctl demo vessel
```

L'exercice intégré doit prouver :

```text
Cargo pump kW
→ PMS load
→ electrical bus state
→ Cargo power availability
→ Cargo flow
```

Voir `docs/06-scenarios/integrated-power-cargo-event.md`.

## 4 — Capturer le protocole

Dans un terminal :

```bash
./labctl capture cargo modbus
```

Dans un autre :

```bash
./labctl demo cargo
```

Ouvre le PCAP et suis :

```text
Modbus function
→ address
→ I/O contract
→ model variable
→ process result
```

Répète pour PMS et propulsion.

## 5 — Mettre en service le Cargo OpenPLC

Démarre :

```bash
docker compose up -d openplc-cargo
```

Connecte OpenPLC Editor à :

```text
https://127.0.0.1:8443
```

Importe/crée le programme depuis :

```text
openplc/cargo/CargoControl.st
```

Configure le Remote I/O :

```text
Host: cargo-io
Port: 5020
Unit ID: 1
```

Utilise `docs/08-reference/tag-registers.md` comme source de mapping.

## 6 — Vérifier la séquence de commande Cargo

Attendu :

```text
Transfer_Enable
→ valve command
→ dynamic valve travel
→ valve-open feedback
→ pump command
→ dynamic pump run-up
→ pump feedback
→ measured flow
→ pumpPowerKW
→ source/destination level response
```

La commande et le retour ne doivent pas changer au même instant.

## 7 — Mettre en service le PMS OpenPLC

Runtime :

```text
https://127.0.0.1:8444
```

Remote I/O :

```text
pms-io:5021
```

Vérifie :

```text
Plant_Enable
→ Gen 1 start
→ Gen 1 ready
→ sync permissive
→ breaker close
→ bus energized
→ load applied
→ reserve evaluated
→ Gen 2 start when required
```

Ne ferme pas le second générateur simplement parce qu'il tourne ; vérifie le permissif de synchronisation exposé par le modèle de processus.

## 8 — Mettre en service le OpenPLC de propulsion

Runtime :

```text
https://127.0.0.1:8445
```

Remote I/O :

```text
propulsion-io:5022
```

Vérifie :

```text
Propulsion_Enable
→ pre-lube
→ lube pressure permissive
→ engine enable
→ fuel / pitch command
→ RPM / propeller torque / vessel response
```

Le profil de navire par défaut ne met pas la puissance mécanique de l'arbre sur le bus PMS. En revanche, il y place la demande électrique des auxiliaires de machinerie.

## 9 — OPC UA

Pour chaque projet OpenPLC :

1. ajoute/active le serveur OPC UA,
2. expose les variables de contrôleur requises,
3. parcours le serveur **en direct**,
4. enregistre les NodeIds / namespace / types de données exacts,
5. enregistre le comportement de Quality et d'horodatage,
6. applique le mode de sécurité choisi,
7. configure seulement ensuite les clients HMI/historian.

Utilise l'assistant de mise en service intégré :

```bash
./labctl opcua cargo
./labctl opcua pms
./labctl opcua propulsion
```

Les preuves sont enregistrées sous `evidence/opcua/`.

Voir `docs/04-build/opcua-commissioning.md`.

## 10 — HMI opérateur

Démarre FUXA :

```bash
docker compose up -d fuxa
```

Ouvre :

```text
http://127.0.0.1:1881
```

Utilise les SVG fondés sur les tâches et la méthode de conception documentés dans :

```text
docs/04-build/task-based-hmi-design.md
docs/04-build/fuxa-commissioning.md
docs/04-build/fuxa-project-workflow.md
```

L'affichage opérateur principal répond aux questions opérationnelles. Les adresses de protocole appartiennent aux diagnostics d'ingénierie, pas à l'écran opérateur de premier niveau.

Une fois les liaisons OPC UA en direct mises en service, exporte le projet HMI exact comme preuve d'ingénierie :

```bash
export FUXA_TOKEN='...'
./labctl fuxa export
```

## 11 — Ingénierie des alarmes

Ouvre :

```text
http://127.0.0.1:8400/catalog
http://127.0.0.1:8400/alarms
http://127.0.0.1:8400/history
http://127.0.0.1:8400/metrics
```

Vérifie :

- le délai d'activation,
- le délai d'effacement,
- l'hystérésis / le seuil de retour là où c'est configuré,
- l'état d'acquittement,
- les alarmes de données périmées (stale),
- la chronologie.

## 12 — Mettre en service les liaisons historian depuis les PLC en direct

Ne **modifie** pas des NodeIds devinés dans la configuration Telegraf de base.

Pour chaque domaine :

```bash
./labctl opcua cargo
./labctl bind-plan cargo
./labctl hist-install cargo

./labctl opcua pms
./labctl bind-plan pms
./labctl hist-install pms

./labctl opcua propulsion
./labctl bind-plan propulsion
./labctl hist-install propulsion
```

Puis compare une valeur OpenPLC en direct avec le NodeId OPC UA exact, son échantillon InfluxDB et sa tendance Grafana.

Test de panne :

1. arrête un runtime PLC,
2. confirme que ses échantillons s'arrêtent,
3. confirme que les autres domaines restent disponibles,
4. redémarre-le et documente l'intervalle de reprise.

## 13 — Zeek / preuve par paquets

Après avoir collecté une capture Modbus :

```bash
./labctl zeek cargo
```

Utilise les journaux Zeek pour la chronologie connexion/protocole et Wireshark pour l'inspection au niveau des paquets.

## 14 — Répéter l'événement intégré à travers les PLC

Après la mise en service des PLC Cargo, PMS et Propulsion, répète l'histoire de perte de générateur/inter-domaines à travers les chemins normaux opérateur/contrôleur.

Collecte :

```text
Cargo Modbus PCAP
PMS Modbus PCAP
PLC online state
alarm chronicle
Vessel Coordinator state
historian trends
operator screenshots
written timeline
```

## 15 — Expliquer une valeur et un événement

Une construction n'est pas terminée tant que tu ne peux pas expliquer une valeur :

```text
model equation
→ FMU output
→ I/O register
→ Modbus message
→ PLC symbol
→ OPC UA node
→ HMI / historian
```

et expliquer un événement :

```text
root cause
→ controller / process transition
→ cross-system consequence
→ alarm transition
→ packet evidence
→ recovery
```

Si une flèche est esquivée à la main, la visite n'est pas terminée.

## À retenir

**Équation → E/S → PLC → protocole → opérateur/historique → preuve.** Si tu ne peux pas tracer un point dans les deux sens, la mise en service est incomplète.

## Explique-le en 60 secondes

Suis un échantillon de flux Cargo depuis son équation de processus jusqu'à son paquet et son point dans l'historian.
