# 04 — Architecture : zones, conduits et ground truth

## Pourquoi c'est important

Un lab ne peut pas évaluer du « trafic inattendu » si le trafic attendu n'est pas d'abord défini.

## Visite visuelle

Compare :

- K-Chief distributed automation : https://www.kongsberg.com/globalassets/kongsberg-maritime/km-products/product-documents/k-chief-600-marine-automation-system/
- Lee (2024) Figure 10, réseau LNGC PMS-HIL : https://www.mdpi.com/2077-1312/12/7/1236

## Accroche mémoire

```text
ZONE = who belongs together
CONDUIT = who has a justified reason to talk
GROUND TRUTH = exactly which path is expected
```

## Conduits de contrôle de référence

La topologie de référence à serveur unique fixe les identités afin que les preuves soient reproductibles :

```text
Cargo PLC       → Cargo I/O        TCP/5020
PMS PLC         → PMS I/O          TCP/5021
Propulsion PLC  → Propulsion I/O   TCP/5022
```

La politique de sécurité dans `security/conduits.json` est lisible par machine et testée face à l'adressage de Compose.

## Pourquoi Docker Compose est le réglage par défaut

Le projet est conçu pour tourner en continu sur un seul serveur. Docker Compose v2 + systemd conserve :

- des identités de test fixes,
- des captures simples au niveau du namespace,
- un démarrage et une récupération déterministes,
- moins de bruit d'orchestration.

k3s/Kubernetes reste optionnel quand la question de recherche est Kubernetes lui-même.

## Exemple résolu — source Modbus inattendue

Attendu :

```text
172.28.20.10 → 172.28.20.20:5020
```

Observé :

```text
172.28.20.99 → 172.28.20.20:5020
```

La question n'est plus « est-ce que cela a l'air suspect ? ». Le classificateur compare les preuves observées au ground truth déclaré.

## Action de laboratoire

```bash
./labctl config-check
./labctl capture cargo modbus
./labctl zeek cargo
```

Ensuite, utilise `security/conduit_classifier.py` sur les preuves de connexion Zeek générées.

## Explique-le en 60 secondes

Pourquoi une identité stable compte-t-elle pour une expérience sur des sources de contrôle inattendues ?

## Aller plus loin

- [System design](../03-architecture/system-design.md)
- [Deployment decision](../03-architecture/deployment-decision.md)
- [Technology selection](../08-reference/technology-selection.md)
