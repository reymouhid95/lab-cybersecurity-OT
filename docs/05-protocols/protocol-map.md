# Carte des protocoles

## Sources visuelles

Les chapitres de protocoles utilisent les sources officielles Modbus, OPC Foundation, NMEA et IEC, ainsi que les captures de paquets générées par le lab en cours d'exécution. Le visuel important, c'est le message réel et sa conséquence de processus, pas une carte de logos de protocoles.

| Interface | Protocole / signal | Rôle dans le cours |
|---|---|---|
| OpenPLC ↔ I/O virtuelles | Modbus TCP | I/O de processus |
| OpenPLC → historian | OPC UA | Intégration d'information |
| replay de navigation | NMEA 0183 | données de navigation maritime |
| référence navigation avancée | NMEA 2000 | réseau maritime basé sur CAN |
| référence Ethernet maritime avancée | IEC 61162-450/460 | Ethernet de navigation maritime |
| OpenPLC Editor → Runtime | HTTPS / API runtime | gestion de l'ingénierie |

Le projet ne revendique pas que ce sont les seuls protocoles sur un transporteur LNG.
