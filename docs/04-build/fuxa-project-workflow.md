# Flux de travail du projet FUXA — Construire une fois, exporter, relire et reproduire

FUXA est la couche HMI/SCADA destinée à l'opérateur. Elle est volontairement maintenue séparée du portail pédagogique.

## Responsabilités

```text
FUXA
  Operator task displays
  Commands allowed to operators
  Process alarms / status

Learning Portal
  Explains the lab
  Shows provenance and architecture
  Does not control the plant

OpenPLC Editor
  Engineering configuration
  PLC program deployment
```

## Pourquoi un projet pré-lié n'est pas livré

Les espaces d'adresses OPC UA d'OpenPLC sont créés par les projets Editor déployés. Livrer des NodeIds devinés rendrait le dépôt plus abouti tout en rendant la première étape réelle de mise en service peu fiable.

L'ordre correct est :

```text
Deploy OpenPLC
→ browse OPC UA
→ verify NodeIds
→ bind FUXA tags
→ test operator screen
→ export exact FUXA project
→ commit/share sanitized project
```

## Démarrer FUXA

```bash
docker compose up -d fuxa
```

Ouvre :

```text
http://127.0.0.1:1881
```

## Amorçage visuel optionnel

Le dépôt livre une coquille de projet FUXA à trois vues **non liée** :

```text
fuxa/project-unbound.fuxap
```

Elle contient les graphismes d'affichage de tâches Cargo, PMS et Propulsion mais ne contient volontairement **aucun périphérique et aucun lien de balises fictif**.

Après avoir configuré une clé ou un jeton d'API FUXA, elle peut être chargée comme point de départ visuel :

```bash
export FUXA_API_KEY='...'
./labctl fuxa bootstrap
```

Lie ensuite les vues aux NodeIds prouvés par les preuves de découverte OPC UA et de plan de binding.

## Construire les trois vues opérateur

Le dépôt inclut des ressources de conception d'affichage de tâches pour :

- Cargo,
- Power Management,
- Propulsion.

Utilise les conceptions sous :

```text
fuxa/widgets/
```

et la philosophie d'affichage dans :

```text
docs/04-build/task-based-hmi-design.md
```

## Exporter le projet mis en service

FUXA actuel expose une API de projet complet. Après avoir configuré l'authentification, fournis un jeton d'accès ou une clé d'API à l'outil d'aide.

Exemple :

```bash
export FUXA_TOKEN='...'
./labctl fuxa export
```

Fichier de preuve par défaut :

```text
evidence/fuxa/fuxa-project.json
```

Ce fichier est exactement le projet renvoyé par la HMI en cours d'exécution.

## Valider un projet exporté

```bash
./labctl fuxa validate /evidence/fuxa/fuxa-project.json
```

L'outil vérifie les champs obligatoires de la coquille de projet et rapporte le nombre de périphériques et de vues.

## Importer un projet relu

L'import remplace le projet complet en cours de vie, donc l'outil exige une action explicite :

```bash
./labctl fuxa import /evidence/fuxa/fuxa-project.json
```

Relis le fichier et retire les identifiants ou les secrets propres à l'environnement avant de le committer sur GitHub.

## Leçon de sécurité

Un projet HMI n'est pas seulement du graphisme. Il peut contenir :

- des points de terminaison de périphériques,
- des mappings de balises,
- des commandes,
- des scripts,
- la navigation et la mise en page,
- la configuration d'alarmes.

Traite la sauvegarde et le contrôle des changements du projet comme faisant partie de la gestion de configuration OT.
