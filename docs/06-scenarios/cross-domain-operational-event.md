# Événement opérationnel inter-domaines — Puissance, Cargo et auxiliaires de propulsion

## Visuel principal

Utilise la timeline synchronisée réelle de l'événement Cargo/PMS/Propulsion ainsi que les preuves de paquets issues de l'expérience. Une figure d'architecture statique n'est pas une preuve de comportement inter-systèmes.

Cet exercice est le premier scénario où les trois domaines exécutables influencent l'un l'autre.

## Profil de navire sélectionné

Le profil d'entraînement représente une **propulsion principale mécanique**.

Par conséquent :

```text
Main shaft propulsion ≠ main PMS propulsion load
```

Le PMS fournit :

- la demande électrique des pompes Cargo,
- la demande électrique des auxiliaires de propulsion/machine,
- la charge hôtelière/auxiliaire du navire.

Cela évite de modéliser à tort un navire à propulsion mécanique comme un navire à propulsion électrique.

## Dépendance inter-systèmes

```text
Cargo pump power ─────────────┐
                              ▼
Propulsion auxiliary load → PMS bus
                              │
                              ├── Cargo power available
                              └── Propulsion auxiliary power available
```

## Première exécution : chemin de mise en service processus/E/S

Démarre la couche modèle/E/S :

```bash
./labctl build
```

Capture au moins le trafic Modbus Cargo et PMS dans des terminaux séparés si tu le souhaites :

```bash
./labctl capture cargo modbus
./labctl capture pms modbus
```

Lance :

```bash
./labctl demo vessel
```

Cela contourne volontairement OpenPLC. Le but est de valider la physique, les E/S et les dépendances inter-systèmes avant d'ajouter le comportement du contrôleur.

Le scénario écrit une timeline structurée vers :

```text
evidence/live/vessel/commissioning-timeline.jsonl
```

Chaque phase enregistre :

- les registres/retours Cargo,
- les registres/retours PMS,
- les registres/retours de propulsion,
- les liens Vessel Coordinator,
- l'état d'alarme courant.

## Phase 0 — état neutre connu

Attendu :

- aucun générateur connecté,
- aucun transfert Cargo,
- moteur à l'arrêt,
- valeurs processus à leur état dynamique initial.

## Phase 1 — établir le bus électrique

```text
Gen 1 start
→ speed rises
→ ready
→ breaker closes
→ bus at nominal region
→ hotel load applied
```

Vérifie les mesures PMS et le retour du disjoncteur.

## Phase 2 — pré-lubrification de propulsion

```text
PMS bus
→ auxiliary power available
→ pre-lube command
→ lube-oil pressure rises
→ propulsion auxiliary kW rises
→ PMS external auxiliary load rises
```

L'arbre principal reste mécanique ; seul le chargement auxiliaire est couplé électriquement.

## Phase 3 — moteur et opération Cargo

Propulsion :

```text
pre-lube healthy
→ engine enable
→ fuel + pitch
→ RPM / torque / vessel-speed response
```

Cargo :

```text
valve command
→ valve feedback
→ pump command
→ pump feedback
→ flow
→ pump electrical kW
→ PMS external Cargo load
```

À ce stade, le système électrique devrait porter la demande hôtelière + Cargo + auxiliaires machine.

## Phase 4 — perte du Générateur 1 avant la redondance de secours

Le Générateur 2 a été démarré, mais son disjoncteur n'est pas encore fermé.

Déclenche le Générateur 1.

Propagation de dépendance attendue :

```text
Gen 1 trip
→ bus unavailable / frequency collapse
→ Cargo powerAvailable = false
→ Cargo pump speed decays
→ flow decays

and

→ propulsion auxPowerAvailable = false
```

La contribution de lubrification entraînée par le moteur peut préserver la lubrification une fois que le moteur tourne déjà ; la dépendance électrique de pré-lubrification reste visible dans le modèle machine. Il s'agit d'un choix de modélisation documenté dans `model-assumptions.md`.

## Phase 5 — récupération du Générateur 2

Attends que Gen 2 soit prêt et que la condition de synchronisation simplifiée du modèle soit vraie.

Ferme son disjoncteur.

Attendu :

```text
bus restored
→ dependent auxiliary power restored
→ Cargo pump may recover if its command remains active
→ process state stabilizes
```

## Deuxième exécution : exercice final piloté par le PLC

Après la mise en service des trois projets OpenPLC, répète l'événement via la logique du contrôleur au lieu du client de mise en service.

Compare maintenant :

```text
controller decision
↔ Modbus traffic
↔ process state
↔ alarm chronology
↔ OPC UA
↔ historian
```

## Questions d'enquête

1. Quel sous-système en est la cause initiatrice ?
2. Quel sous-système se contente d'afficher une conséquence ?
3. Quels messages Modbus étaient des commandes et lesquels des mesures ?
4. La chronologie des alarmes a-t-elle préservé l'ordre causal ?
5. La visibilité historique est-elle restée disponible pendant l'événement électrique ?
6. Qu'est-ce qui serait différent sur un profil de navire diesel-électrique / à propulsion électrique ?

## Cahier des preuves

Complète `cross-layer-evidence-workbook.md` à partir de la timeline générée et des PCAP.
