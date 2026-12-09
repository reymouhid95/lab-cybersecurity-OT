# Scénario intégré — Déclenchement du générateur pendant un transfert Cargo

## Visuel principal

Le visuel principal de ce scénario est la **timeline d'événement mesurée issues de l'exécution** : demande électrique de la pompe Cargo, fréquence/réserves/état des générateurs du PMS, alarmes et les horodatages PCAP/Zeek correspondants. Génère-le à partir des preuves plutôt que d'utiliser un dessin statique.

Cet exercice prouve que les trois couches logicielles ne sont pas des tableaux de bord indépendants.

**Le processus Cargo produit une charge électrique calculée**, le PMS voit cette charge, et le PMS peut couper l'alimentation Cargo.

## Architecture

```text
Cargo FMU
  │ pumpPowerKW
  ▼
Vessel Coordinator
  │ externalCargoLoadKW
  ▼
PMS FMU
  │ bus / shedCargo
  ▼
Vessel Coordinator
  │ powerAvailable
  ▼
Cargo FMU
```

## Mise en service intégrée pré-PLC

Démarre la couche processus :

```bash
./labctl build
```

Capture le trafic Cargo et PMS dans des terminaux séparés si tu le souhaites :

```bash
./labctl capture cargo modbus
./labctl capture pms modbus
```

Lance :

```bash
./labctl demo vessel
```

Cet exercice de mise en service contourne volontairement les PLC et prouve d'abord la **dépendance processus/E/S inter-systèmes**.

Narration attendue :

```text
Generator 1 starts
→ bus energizes
→ hotel load applied
→ Cargo valve opens
→ Cargo pump bank runs
→ Cargo pumpPowerKW rises
→ PMS total load rises
→ Generator 2 begins run-up
→ Generator 1 trips before redundancy is established
→ bus is lost
→ coordinator sets Cargo powerAvailable = FALSE
→ Cargo pump speed/flow decay
→ Generator 2 reaches ready state
→ Generator 2 breaker energizes dead bus
→ coordinator restores Cargo power
→ pump/flow recover
```

## Après la mise en service d'OpenPLC

Répète la même histoire d'exploitation via :

```text
operator HMI
→ OpenPLC control logic
→ Modbus I/O
→ process models
```

Le dossier de preuves final devrait contenir :

- le PCAP Modbus Cargo,
- le PCAP Modbus PMS,
- la chronique des alarmes,
- l'état processus Cargo/PMS,
- l'état en ligne du PLC,
- la tendance historian,
- la timeline d'incident écrite.

## Ce que le scénario enseigne

### Dépendance
Le transfert Cargo dépend de la disponibilité électrique.

### Contexte
Une perte de débit Cargo peut être causée par le système électrique ; ce n'est pas automatiquement une panne du PLC Cargo.

### Corrélation
Deux domaines doivent être placés sur une seule timeline.

### Spécificité d'architecture
Ce scénario n'affirme pas qu'un déclenchement de générateur retire directement la propulsion mécanique par arbre dans le profil sélectionné.
