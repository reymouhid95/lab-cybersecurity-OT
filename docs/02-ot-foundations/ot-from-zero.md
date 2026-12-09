# OT à partir de zéro

## Le plus petit modèle OT utile

```text
Human
  ↓
HMI / Engineering
  ↓
PLC
  ↓
I/O
  ↓
Physical process
  ↑
Measurement / feedback
```

## Cycle de balayage du PLC

Un PLC réalise répétitivement un balayage :

1. lire les entrées,
2. exécuter la logique,
3. écrire les sorties,
4. recommencer.

Le cycle est important car la logique OT dépend de l'état et du temps.

## Commande

Ce que l'automate ou l'opérateur demande.

## Sortie

Ce que l'automate pilote vers le terrain.

## Retour

Confirmation indépendante de l'état de l'équipement.

## Mesure

Une valeur qui représente le processus lui-même.

Ces grandeurs ne sont pas interchangeables.

Exemple :

```text
Pump command = ON
Pump output = ON
Pump feedback = OFF
Flow = 0
```

Les causes possibles incluent :
- moteur/variateur en panne,
- retour défaillant,
- erreur de câblage ou de configuration,
- processus bloqué,
- mappage de commande incorrect.

Une cyberattaque n'est qu'une explication parmi d'autres.

## À retenir

**La commande est une intention. La sortie est la mise en action. Le retour est l'état de l'équipement. La mesure est l'état du processus.** Ne les réduis pas à un seul tag.

## Explique-le en 60 secondes

Utilise l'exemple d'une pompe pour expliquer la différence entre commande, sortie, retour et mesure de débit.
