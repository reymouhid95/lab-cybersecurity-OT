# Scénario — Transfert Cargo normal

Pour ta première session d'apprentissage en E/S direct, utilise
l'[enquête Cargo guidée](first-cargo-investigation.md) : elle inclut la mise en
place de l'alimentation, les commandes exactes, le décodage des registres et les
observations attendues. Cette page décrit la séquence PLC mise en service
ultérieure et ses exigences de preuves.

## Objectif

Prouver la transition d'état attendue.

## État initial

```text
pump command = OFF
valve command = CLOSED
flow ≈ 0
source level stable
destination level stable
```

## Action

Active le mode de transfert et demande l'opération vanne/pompe.

## Séquence attendue

```text
valve command
→ valve feedback
→ pump command
→ pump feedback
→ flow rises
→ source level falls
→ destination level rises
```

## Preuves

Collecte :
- la séquence de paquets Modbus,
- l'état en ligne du PLC,
- l'état process-runtime,
- la tendance historian.

Le scénario n'est complet que si les quatre racontent la même histoire.
