# Cahier de preuves inter-couches

Utilise cette feuille de travail pour chaque scénario significatif.

Le but est d'empêcher une enquête de devenir une collection de captures d'écran déconnectées.

## Identité du scénario

```text
Exercise:
Operator objective:
Initial plant state:
Expected final state:
Domain(s): Cargo / PMS / Propulsion / Navigation / cross-system
```

## 1 — Établir le scénario processus attendu

Avant de toucher à Wireshark, écris la séquence causale attendue.

Exemple :

```text
Cargo transfer enable
→ valve command
→ valve feedback
→ pump command
→ pump feedback
→ flow
→ source level ↓
→ receiving level ↑
→ Cargo pump kW ↑
→ PMS load ↑
```

Si tu n'arrives pas à écrire le scénario attendu, tu n'as pas encore de baseline utile.

## 2 — Tableau commande / protocole

| Temps | Source | Destination | Protocole | Opération | Adresse / Nœud | Signification attendue |
|---|---|---|---|---|---|---|
| | | | Modbus TCP | | | |
| | | | OPC UA | | | |

Pour Modbus, note :

- le code de fonction,
- l'adresse,
- la valeur brute,
- le sens technique décodé,
- si la source appartient au conduit attendu.

## 3 — Tableau contrôleur

| Temps | Symbole PLC | Précédent | Nouveau | Pourquoi a-t-il changé ? |
|---|---|---:|---:|---|
| | | | | |

Distingue :

```text
operator command
controller output
field/I/O feedback
process measurement
protective condition
```

## 4 — Tableau processus

| Temps | Variable processus | Valeur | Direction attendue | Cohérent ? |
|---|---|---:|---|---|
| | flow | | ↑ / ↓ / stable | |
| | level | | ↑ / ↓ / stable | |
| | frequency | | ↑ / ↓ / stable | |
| | RPM | | ↑ / ↓ / stable | |

## 5 — Chronologie des alarmes

| Temps | Alarme | Transition | Priorité | Cause initiatrice ou symptôme en aval ? |
|---|---|---|---|---|
| | | ACTIVE / ACK / CLEARED | | |

L'alarme la plus ancienne n'est pas automatiquement la cause racine, mais la chronologie t'empêche de traiter chaque symptôme comme un incident indépendant.

## 6 — Historian / vérification de visibilité

Pour chaque point important, note :

```text
PLC online value:
OPC UA NodeId:
Quality/status:
Source/server timestamp:
Historian timestamp:
Grafana value:
```

Demande-toi si la couche d'information est fraîche et digne de confiance.

## 7 — Explications concurrentes

Écris au moins trois explications plausibles avant de décider.

Exemple pour `pump command ON + feedback ON + measured flow low` :

1. panne pompe/processus,
2. problème de mesure de débit,
3. problème d'E/S / de mapping,
4. problème de dépendance électrique,
5. commande non autorisée / problème de chemin de contrôle.

## 8 — Preuves qui éliminent chaque explication

| Hypothèse | Preuve pour | Preuve contre | Résultat |
|---|---|---|---|
| | | | |

## 9 — Cause racine et propagation

```text
Initiating event
→ first affected layer
→ cross-system dependency
→ downstream alarms
→ operator consequence
```

## 10 — Preuve de récupération

Ne t'arrête pas à « alarme effacée ».

Vérifie :

- le programme/état de contrôle PLC attendu,
- la carte E/S correcte,
- le retour du processus à un état de fonctionnement connu,
- le chemin de communication attendu,
- le retour normal de l'état d'alarme,
- la fraîcheur restaurée du historian,
- la possibilité de répéter le scénario normal.

## 11 — Reformulation

Un exercice est complet lorsque tu peux expliquer l'événement de mémoire :

> qui voulait quoi → quel message a traversé quel conduit → quel point PLC/E/S a changé → comment le processus a réagi → quelles alarmes sont apparues → quelles preuves ont établi la cause racine.
