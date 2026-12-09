# 07 — Académie des protocoles : du message à la conséquence de processus

## Pourquoi c'est important

Un protocole, ce n'est pas un numéro de port. Tu dois pouvoir pointer un message capturé et expliquer ce qu'il signifie sur le plan opérationnel.

## Accroche mémoire

```text
WHERE → WHO TALKS → MESSAGE → MEANING → PROOF
```

## Visite visuelle

Garde les pages officielles Modbus, OPC Foundation, NMEA et IEC ouvertes pendant que tu travailles. Après la mise en service, remplace les visuels conceptuels par tes propres captures d'écran Wireshark, navigateur OPC UA et replay/capture issues du banc de test en cours d'exécution.

## Modbus TCP

Source officielle : https://www.modbus.org/modbus-specifications

```text
Ethernet → IP → TCP → MBAP → Function → Address → Data
```

La **carte des périphériques** transforme l'adresse et la donnée en signification I/O.

Exemple résolu : une réponse FC04 contient le registre de flux Cargo brut ; la carte I/O indique son facteur d'échelle ; le tag PLC indique comment la logique de contrôle la voit.

## OPC UA

Source officielle : https://opcfoundation.org/about/opc-technologies/opc-ua/

Pense :

```text
NodeId + DataType + Value + Quality + Time
```

Le lab effectue une découverte en direct avant l'installation du historian, afin qu'un identifiant deviné ne puisse pas silencieusement devenir une « vérité ».

## NMEA 0183

Source officielle : https://www.nmea.org/nmea-0183.html

Ancien modèle série talker/listener. Sans matériel GNSS, le lab rejoue un flux NMEA réel enregistré via l'outillage GPSD et le signale explicitement comme un replay.

## NMEA 2000 / CAN

Source officielle : https://www.nmea.org/nmea-2000.html

Réseau maritime multi-appareils basé sur CAN. L'extension logiciel peut enseigner la mécanique CAN avec SocketCAN, mais elle ne redistribue pas les définitions PGN sous licence et ne revendique pas la certification NMEA 2000.

## CAN / J1939

J1939 est enseigné comme concept de réseau machine uniquement là où le contexte équipement/fournisseur le rend pertinent. Il n'est pas affirmé comme protocole universel des moteurs de transporteur LNG.

## IEC 61162-450 / 460

IEC 61162-460:2024 est une référence Ethernet maritime sûreté/sécurité superposée à l'environnement 61162-450. Le lab enseigne l'architecture et le contexte de sécurité, mais ne revendique pas la conformité.

## Action de laboratoire — prouver un message Modbus

```bash
./labctl capture cargo modbus
# perform a controlled Cargo operation
./labctl zeek cargo
```

Dans Wireshark, identifie une transaction et explique-la de la couche 2 jusqu'à la signification de processus.

## Explique-le en 60 secondes

Pourquoi « Modbus = TCP/502 » est-il une explication insuffisante ? Quelle information supplémentaire donne un sens physique à un registre ?

## Aller plus loin

- [Ethernet/IP/TCP](../05-protocols/ethernet-ip-stack.md)
- [Modbus TCP](../05-protocols/modbus-tcp.md)
- [OPC UA](../05-protocols/opc-ua.md)
- [NMEA](../05-protocols/nmea.md)
- [CAN/J1939](../05-protocols/can-j1939.md)
- [Laboratoires de paquets](../05-protocols/packet-labs.md)
