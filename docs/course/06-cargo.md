# 06 — Cargo : de la physique du transfert aux preuves

## Pourquoi c'est important

Le Cargo est l'endroit où la physique du processus, le séquençage des commandes, le contexte de sécurité maritime et les preuves de cybersécurité deviennent un seul récit.

## Profil opérationnel utilisé par le modèle exécutable

Le modèle de base est explicitement un **profil de déchargement de navire** afin que la demande électrique de la pompe de chargement du navire puisse être couplée de façon défendable au PMS.

Ce n'est pas une animation ambiguë « cuve A → cuve B ».

## Visite visuelle — vrai HMI Cargo et contexte de sécurité

Utilise :

- Guide SIGTTO pour l'HMI de la salle de contrôle Cargo : https://www.sigtto.org/publications/recommendations-for-cargo-control-room-hmi/
- Systèmes ESD SIGTTO : https://www.sigtto.org/publications/esd-systems/
- Wärtsilä Gas Solutions : https://www.wartsila.com/marine/products/gas-solutions

## Accroche mémoire

```text
PERMIT → VALVE → FEEDBACK → PUMP → FEEDBACK → FLOW → INVENTORY
```

Cette chaîne tient dans un seul mot pour chaque étape : on autorise, on ouvre, on observe, on pompe, on observe encore, on mesure le flux, on suit l'inventaire.

## Modèle de processus

Le modèle inclut des dynamiques déterministes telles que :

- la course de la vanne,
- la réponse de la pompe,
- le comportement de transfert dépendant de la hauteur de charge,
- le retard du capteur,
- l'inventaire de la cuve du navire,
- la pression à la source,
- la demande électrique,
- des pannes de blocage et de capteur déterministes.

Chaque simplification est documentée dans `model-assumptions.md`.

## Exemple résolu — chemin bloqué

Condition de panne :

```text
Valve feedback = OPEN
Pump feedback  = RUNNING
Measured flow  ≈ 0
Pump electrical demand > 0
```

C'est volontairement différent d'une panne de pompe.

Les preuves réseau peuvent prouver que les commandes ont bien été envoyées. Les preuves de processus, elles, montrent que l'opération commandée n'a pas produit la réponse hydraulique attendue.

## Expérience

```bash
./labctl new-run EXP-CARGO-BLOCKED-FLOW
```

Collecte la capture Modbus du Cargo, la chronologie d'état et la chronologie d'alarme, puis évalue le run.

## Leçon de cybersécurité

Un investigateur attentif au processus demande si **l'état commandé, le retour des équipements et la conséquence mesurée concordent**. C'est plus utile que d'étiqueter chaque écriture de registre inhabituelle comme une « attaque ».

## Explique-le en 60 secondes

Explique le scénario de flux bloqué en utilisant la commande, le retour, la réponse du processus, la demande électrique et les preuves par paquets.

## Aller plus loin

- [Système Cargo](../01-vessel/cargo-system.md)
- [Modèle de processus](../04-build/process-model.md)
- [Scénario d'intégrité de processus](../06-scenarios/process-integrity.md)
