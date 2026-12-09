# Rationalisation des alarmes et chronique

La couche d'alarmes n'est pas une liste de balises rouges.

Les recommandations publiques de SIGTTO sur la gestion des alarmes des navires gaziers avertissent que les systèmes de cargaison modernes peuvent générer des avalanches d'alarmes, des alarmes qui chatternt ou qui sont passagères/périmées, ainsi qu'une perte de confiance de l'opérateur. Elle recommande une approche du cycle de vie couvrant la philosophie, l'identification, la rationalisation, la conception, l'implémentation, l'exploitation, la maintenance, le suivi, la gestion du changement et l'audit.

Source officielle :
https://www.sigtto.org/publications/recommendations-for-management-of-cargo-alarm-systems/

## Ce que ce dépôt implémente

Les définitions d'alarmes se trouvent dans :

```text
alarms/catalog.json
```

Chaque définition inclut :

- la priorité,
- le domaine de processus,
- les conditions de déclenchement,
- le délai d'activation,
- le délai d'effacement,
- la conséquence,
- la réaction de l'opérateur,
- la justification.

La chronique pédagogique des alarmes gère ensuite :

```text
NORMAL
  ↓ condition persists for activation delay
ACTIVE / UNACKNOWLEDGED
  ↓ acknowledge
ACTIVE / ACKNOWLEDGED
  ↓ condition clears for clear delay
RETURN TO NORMAL
```

## Pourquoi les délais existent

Une alarme de débit ne doit pas se déclencher pendant la première fraction de seconde alors qu'une pompe ou une vanne se déplace encore vers un état de fonctionnement stable.

Une alarme lente de température du refroidissement ne doit pas chatter quand un échantillon numérique franchit un seuil et revient immédiatement.

C'est pourquoi les alarmes ont une qualification temporelle délibérée.

## Alarme ≠ déclenchement

Le moteur d'alarmes décrit la condition anormale à l'apprenant ou à l'opérateur.

La logique de protection du PLC et du modèle détermine l'action de commande.

Ces rôles restent séparés.

## Questions de rationalisation

Pour chaque nouvelle alarme, réponds :

1. Quelle condition anormale représente-t-elle ?
2. Pourquoi l'opérateur doit-il le savoir maintenant ?
3. Quelle est la conséquence de l'absence de réaction ?
4. Quelle est la première réaction attendue ?
5. Une alarme est-elle nécessaire, ou s'agit-il seulement d'un événement ou d'un état ?
6. Quelle priorité est justifiée ?
7. Un délai ou une hystérésis doit-il supprimer le comportement nuisible ?
8. Quelles alarmes liées pourraient se déclencher en avalanche en même temps ?

## API

```text
GET  /catalog
GET  /alarms
GET  /history
POST /ack/{alarm_id}
```

L'API est une chronique pédagogique. Les définitions finales d'alarmes opérateur FUXA doivent être créées à partir des nœuds OPC UA du PLC mis en service.


## Seuils d'hystérésis / de retour à la normale

Certaines alarmes utilisent une condition d'effacement différente du seuil d'activation.

Exemple :

```text
Under-frequency activates below 58.5 Hz
Under-frequency clears at/above 59.0 Hz
```

L'écart empêche des transitions d'activation et d'effacement répétées quand le signal oscille autour d'une frontière.

Le catalogue exprime cela avec :

```json
"conditions": [...],
"clear_conditions": [...]
```

## Alarmes de données périmées

Le moteur d'alarmes traite aussi la **perte de visibilité fraîche du processus** comme une condition anormale séparée.

Exemples :

```text
CARGO_DATA_STALE
PMS_DATA_STALE
PROPULSION_DATA_STALE
```

Cela ne signifie pas que le processus physique a échoué. Cela signifie que la couche opérateur/apprentissage ne peut plus vérifier l'état actuel.

Cette distinction est centrale pour la réponse à incident OT :

```text
process failure ≠ control failure ≠ visibility failure
```
