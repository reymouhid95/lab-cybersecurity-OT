# Frontière des sources d'alarme

Le dépôt contient deux concepts d'alarme à des fins différentes. Ils ne doivent pas être confondus.

## 1 — Chronique pédagogique des alarmes

Le `alarm-engine` observe l'état du processus/navire logiciel et applique le catalogue de rationalisation.

Son but est d'enseigner :

- le délai d'activation d'alarme,
- le délai d'effacement,
- la priorité,
- l'état d'acquittement,
- la séquence chronologique,
- les avalanches d'alarmes / alarmes consécutives,
- la reconstruction de la chronologie de la cause racine.

C'est une **couche indépendante d'enseignement/validation**. Ce n'est pas le système d'alarmes de l'opérateur du navire et il n'est pas approuvé par une société de classification.

## 2 — Alarmes de la HMI opérateur

Après la mise en service d'OpenPLC, la HMI opérateur doit consommer les variables réelles du contrôleur exposées via l'interface mise en service.

La chaîne préférée est :

```text
process model
→ I/O
→ OpenPLC control/alarm state
→ live OPC UA NodeId
→ FUXA operator display/alarm
```

Cela empêche l'écran opérateur de contourner le contrôleur et de lire un raccourci réservé à l'enseignement.

## Pourquoi garder les deux ?

La chronique pédagogique nous fournit une chronologie de référence indépendante.

C'est utile quand tu te demandes :

> L'alarme opérateur est-elle arrivée au bon moment, ou la voie HMI/contrôleur a-t-elle perdu ou retardé l'état ?

## Règle

N'appelle pas le `alarm-engine` le système d'alarmes du navire dans les captures d'écran, les textes publiés ou les démonstrations. Étiquette-le **Chronique pédagogique des alarmes**.
