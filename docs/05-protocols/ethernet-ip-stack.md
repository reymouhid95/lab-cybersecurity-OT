# Ethernet / IP / TCP — les couches sous le lab

## Modèle de mémoire

```text
Ethernet: who is on this local network?
IP: where is the host?
TCP: how do we deliver an ordered stream?
Application protocol: what does the message mean?
```

## Exemple résolu — une lecture Modbus

Une trame Wireshark peut contenir simultanément :

1. adresse MAC source/destination Ethernet,
2. IPv4 source/destination,
3. port TCP source → port destination 5020,
4. en-tête Modbus/TCP MBAP,
5. code de fonction et requête de registre.

Ne t'arrête pas au « port 502 ». Suis la trame jusqu'à pouvoir nommer la variable de processus exacte renvoyée par ce registre.
