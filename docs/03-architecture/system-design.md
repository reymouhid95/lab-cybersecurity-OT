# Conception du système

## Visite guidée

Compare deux références réelles avant l'architecture logicielle :

- K-Chief, automatisation marine distribuée : https://www.kongsberg.com/globalassets/kongsberg-maritime/km-products/product-documents/k-chief-600-marine-automation-system/
- réseau LNGC PMS-HIL, figure 10 (CC BY 4.0) : https://www.mdpi.com/2077-1312/12/7/1236

**Remarque :** contrôle distribué, interfaces nommées et séparation entre les systèmes simulateur/objet d'essai/opérateur. Le laboratoire préserve ces idées d'architecture sans prétendre à une équivalence constructeur.

L'architecture est organisée autour de fonctions et de frontières de confiance.

## Zones

- Ingénierie
- Cargo Control
- Process / I/O
- Historian / Opérations
- Navigation
- Surveillance de sécurité
- Externe / Référence ship-shore

## Conduits

Un conduit n'existe que s'il existe une raison opérationnelle.

Exemple :

```text
OpenPLC → Virtual I/O
Purpose: read measurements and command actuators
Protocol: Modbus TCP
```

```text
Telegraf → OpenPLC
Purpose: collect process state
Protocol: OPC UA
```

## Pourquoi c'est mieux qu'un laboratoire à plat

Si chaque service peut joindre tous les autres services, l'apprenant ne peut pas distinguer :

- le trafic opérationnel,
- le trafic de maintenance,
- le trafic de supervision,
- le trafic relatif à la sûreté,
- l'accessibilité inutile.

La segmentation fait partie de la leçon, pas de la décoration.

## À retenir

**Zone = actifs pour lesquels il existe une raison de leur faire confiance ou de les regrouper. Conduit = communication justifiée entre zones.**

## Explique-le en 60 secondes

Choisis un conduit autorisé et explique pourquoi il existe, quel protocole le traverse et ce qui ne devrait *pas* le traverser.
