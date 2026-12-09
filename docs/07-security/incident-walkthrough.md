# Visite guidée d'un incident

## 1. Établis l'état opérationnel

Note :
- le mode de transfert,
- les commandes pompe/vanne,
- les retours,
- le débit,
- les niveaux des cuves,
- l'état de sécurité.

## 2. Préserve les preuves

Enregistre :
- le PCAP,
- les journaux OpenPLC,
- les journaux des I/O virtuels,
- l'état du runtime de processus,
- la chronologie du historian.

## 3. Identifie la couche défaillante

Le problème vient-il de :
- l'intention de l'opérateur,
- la logique PLC,
- le transport Modbus,
- le mapping I/O,
- le modèle de processus,
- le retour (feedback),
- OPC UA,
- le historian ?

## 4. Contiens avec précaution

Ne confonds pas une étape de confinement en cybersécurité avec une procédure d'arrêt sûr du processus.

## 5. Rétablis

Rétablis :
- le programme PLC connu,
- le chemin réseau attendu,
- la carte I/O correcte,
- l'état de processus cohérent.

## 6. Explique l'événement

Un bon rapport final contient :
- ce qui a changé,
- quand,
- où,
- les preuves de protocole,
- la conséquence sur le processus,
- la cause racine,
- l'action corrective.
