# Profil du navire — Qu'est-ce qui est couplé électriquement ?

Une grande source de mauvais diagrammes OT maritimes consiste à traiter chaque méthanier comme s'il utilisait la même architecture de propulsion.

Ce n'est pas le cas.

## Les architectures de propulsion des méthaniers réelles varient

Le matériel public de Wärtsilä documente des méthaniers à propulsion électrique et aussi des dispositions de gazier où un moteur principal entraîne mécaniquement l'hélice tandis que la génération auxiliaire alimente les consommateurs électriques.

Cela change le graphe de dépendance cyber-physique.

### Concept de propulsion électrique

```text
Fuel / prime movers
      ↓
Generators
      ↓
Main electrical bus
      ├── hotel / auxiliaries
      ├── Cargo electrical loads
      └── propulsion drive / motor
```

Un événement électrique grave peut affecter directement la puissance de propulsion.

### Concept de propulsion mécanique

```text
Main engine ───────────────► shaft / propeller

Auxiliary generation
      ↓
Electrical bus
      ├── hotel / auxiliaries
      ├── Cargo pumps
      └── electrically driven machinery auxiliaries
```

La puissance de l'arbre principal n'est pas simplement une charge électrique PMS de plus.

## Profil pédagogique intégré par défaut

Le dépôt utilise :

> **Propulsion principale mécanique avec charges Cargo et auxiliaires de machinerie alimentées électriquement.**

Le fichier de profil est :

```text
vessel/profile.json
```

Le coordinateur inter-systèmes (vessel-coordinator) n'implémente que les dépendances sélectionnées :

```text
Cargo pump model
      │ pumpPowerKW
      ▼
PMS external Cargo load

PMS bus / Cargo shedding
      │
      ▼
Cargo powerAvailable

Propulsion auxiliaries
      │ auxiliaryElectricalLoadKW
      ▼
PMS external auxiliary load

PMS bus
      │
      ▼
Propulsion pre-lube auxiliary power
```

La sortie d'arbre du moteur principal en fonctionnement n'est **pas** placée sur le bus PMS.

## Pourquoi cela compte pour la cybersécurité

Un chemin d'incident dépend de l'architecture du navire.

Par exemple :

```text
Generator trip
```

peut signifier :

- perte d'alimentation des pompes Cargo,
- dégradation HMI/historian,
- pré-lubrification indisponible avant le démarrage du moteur,
- mais pas nécessairement perte immédiate de la propulsion mécanique par l'arbre.

Le lab enseigne la dépendance explicitement au lieu de supposer que chaque panne électrique arrête chaque fonction du navire.
