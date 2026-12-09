# Scénario — Enquête d'intégrité du processus

Le but n'est pas de créer une « attaque ».

Le but est d'enquêter sur un désaccord.

Exemples :

```text
pump command ON
pump feedback ON
flow remains zero
```

ou :

```text
valve command OPEN
valve feedback CLOSED
```

Questions :

1. La commande PLC est-elle correcte ?
2. Modbus a-t-il transporté la commande ?
3. L'état E/S a-t-il changé ?
4. Le modèle de processus a-t-il reçu l'entrée ?
5. Le chemin de retour est-il correct ?
6. OPC UA expose-t-il le même état ?
7. La timeline historian correspond-elle ?

Cette méthode d'enquête se transfère directement vers les labs matériels plus tard.
