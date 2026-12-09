# Historian — Mise en service de données OPC UA en direct

## Règle visuelle

Utilise une capture d'écran d'un navigateur OPC UA en direct et un échantillon Grafana/Influx correspondant, capturés pendant la mise en service. Le projet refuse de publier une capture d'écran fabriquée d'un « historian sain ».

Le historian est volontairement **vide d'entrées OPC UA au moment du checkout du dépôt**.

C'est une décision de conception. Un NodeId appartient à l'espace d'adresses du PLC déployé ; le lab refuse donc de faire semblant qu'un NodeId d'exemple est un tag mis en service.

## Architecture

```text
OpenPLC project deployed
        ↓
live OPC UA address space
        ↓
asyncua discovery
        ↓
verified binding plan
        ↓
Telegraf input fragment
        ↓
InfluxDB
        ↓
Grafana
```

## Étape 1 — découvrir l'OPC UA de Cargo

```bash
./labctl opcua cargo
```

Cet outil parcourt le serveur OpenPLC **en cours d'exécution** et enregistre :

- NodeId,
- BrowseName / DisplayName,
- le type de données,
- StatusCode / Quality,
- l'horodatage source,
- l'horodatage serveur.

Les preuves sont écrites dans :

```text
evidence/opcua/cargo-opcua-discovery.json
evidence/opcua/cargo-opcua-discovery.md
```

Répète l'opération avec `pms` et `propulsion`.

## Étape 2 — résoudre les tags pédagogiques

```bash
./labctl bind-plan cargo
```

Le résolveur compare **l'intention documentée du symbole PLC** aux variables en direct découvertes.

Il réussit uniquement lorsque chaque tag pédagogique requis se résout en exactement un nœud.

Il échoue si un tag est :

- manquant,
- ambigu,
- ou si la découverte ne contient aucune variable en direct correspondante.

Sorties :

```text
evidence/opcua/cargo-binding-plan.json
evidence/opcua/cargo-binding-plan.md
evidence/opcua/cargo-telegraf-fragment.conf
```

## Étape 3 — installer le fragment vérifié

```bash
./labctl hist-install cargo
```

La commande refuse d'installer un plan de liaison incomplet.

En cas de succès, elle copie le fragment généré vers :

```text
historian/generated/cargo.conf
```

et redémarre les services du historian lorsque Docker est disponible.

Le fichier généré est ignoré par Git car il appartient à **ton espace de noms PLC déployé**, pas au dépôt générique.

Répète :

```bash
./labctl opcua pms
./labctl bind-plan pms
./labctl hist-install pms

./labctl opcua propulsion
./labctl bind-plan propulsion
./labctl hist-install propulsion
```

## Étape 4 — vérifier une valeur de bout en bout

Choisis un tag, par exemple le débit mesuré de Cargo.

Compare-le au même instant de fonctionnement dans :

```text
OpenPLC online variable
      ↓
OPC UA client / discovery evidence
      ↓
Telegraf input
      ↓
InfluxDB sample
      ↓
Grafana trend
```

Note le NodeId et les horodatages dans tes notes de preuve.

## Étape 5 — test de panne du chemin de supervision

Ne **stoppe pas** le PLC Cargo. Cela mélangerait la perte du contrôleur ou de la commande avec la panne de supervision que nous essayons de mesurer. Prouve d'abord que le historian est à jour, puis isole uniquement le rattachement du PLC au réseau des opérations :

```bash
./labctl hist-fresh cargo --threshold 5 --out evidence/runs/<run-dir>/freshness-before.json
./labctl opcua-outage cargo start --out evidence/runs/<run-dir>/opcua-outage.json
./labctl capture cargo modbus evidence/runs/<run-dir> --duration 8
./labctl hist-fresh cargo --threshold 5 --out evidence/runs/<run-dir>/freshness-after.json || true
./labctl opcua-outage cargo restore --out evidence/runs/<run-dir>/opcua-outage.json
./labctl zeek cargo evidence/runs/<run-dir>/cargo-modbus.pcap evidence/runs/<run-dir>/zeek
./labctl evaluate EXP-OPCUA-STALE-CARGO evidence/runs/<run-dir>
./labctl verify-run evidence/runs/<run-dir>
```

Attendu :

- le PLC Cargo reste rattaché au conduit Modbus fixe `cargo_control`,
- le chemin OPC UA côté opérations devient injoignable,
- l'enregistrement de panne limité à l'exécution conserve le début de l'isolation, `control_preserved=true` et l'heure de restauration,
- un PCAP Modbus Cargo minuté est capturé pendant la panne de supervision et Zeek prouve au moins une transaction Modbus dans cette fenêtre,
- Telegraf ne peut pas obtenir de nouveaux échantillons Cargo et le historian devient périmé,
- aucun service ne fabrique de valeurs fraîches de remplacement,
- la restauration reconnecte le réseau des opérations enregistré avec la même IP fixe.

L'outil de panne refuse de continuer si le chemin de commande est déjà absent, car cela invaliderait l'expérience.

## Pourquoi c'est important

`LevelSource_m` est un concept humain.

`ns=...;s=...` est l'identité concrète exposée par un serveur particulier en cours d'exécution.

La mise en service est l'acte d'ingénierie qui prouve que ces deux choses désignent la même réalité.
