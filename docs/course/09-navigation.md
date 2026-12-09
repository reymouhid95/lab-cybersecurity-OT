# 09 — Interfaces de navigation sans faire passer le rejeu pour un capteur

## Pourquoi c'est important

Les systèmes de navigation sont eux aussi cyber-physiques, mais leurs protocoles et leur modèle de confiance diffèrent du contrôle machinerie.

## Visite visuelle

Utilise les descriptions publiques officielles de NMEA :

- NMEA 0183: https://www.nmea.org/nmea-0183.html
- NMEA 2000: https://www.nmea.org/nmea-2000.html

Pour le contexte de sécurité Ethernet marine, consulte IEC 61162-460:2024 via IEC: https://webstore.iec.ch/en/publication/82336

## Accroche mémoire

```text
0183 = SERIAL TALKER
2000 = CAN NETWORK
450/460 = MARINE ETHERNET CONTEXT
```

## Rejeu NMEA 0183

Sans GNSS physique, le lab utilise :

```text
recorded NMEA data → gpsfake → gpsd → client
```

C'est du **recorded-data replay**. Le comportement du transport et du parseur est du vrai logiciel ; la position courante n'est pas la vérité d'un capteur en direct.

## Exemple résolu

Quand une phrase de position enregistrée est rejouée, conserve d'abord la phrase brute. Compare ensuite la position, l'heure et la vitesse analysées à l'enregistrement source. Cela sépare :

- la preuve source,
- le transport,
- l'interprétation du parseur.

## Frontière NMEA 2000 / CAN

SocketCAN peut enseigner l'arbitrage, les identifiants, les trames et la mécanique de capture. Il ne doit pas être présenté comme une implémentation complète de NMEA 2000 sans dispositifs conformes réels ni définitions de données normalisées.

## Leçon de sécurité

Avant d'appeler une donnée de navigation « spoofed », demande-toi si la preuve permet de distinguer :

- une source fautive,
- un rejeu,
- une panne d'analyse,
- un défaut de temporalité ou de fraîcheur,
- une perte de transport,
- une manipulation malveillante.

## Action de laboratoire

Utilise le flux de travail de rejeu GPSD documenté dans `navigation/README.md`. Conserve la capture d'origine, lance le rejeu, connecte un client et enregistre à la fois les lignes brutes et la sortie analysée. Arrête ensuite volontairement le rejeu et observe comment le client représente la perte ou la vétusté au lieu d'inventer une position.

Pour l'extension CAN, crée une interface CAN virtuelle uniquement comme exercice de mécanique. Capture les trames avec les outils CAN standard de Linux et explique l'arbitrage ainsi que les champs identifiant et donnée avant d'aborder une quelconque signification des couches supérieures marines. Le cours doit toujours indiquer quelle couche est démontrée.

## Preuves

Conserve ensemble trois artefacts : l'enregistrement source, la sortie brute du rejeu et la sortie normalisée du client. Rends ainsi les erreurs de parseur distinguables des anomalies des données source. Pour CAN, garde la commande utilisée pour créer l'interface virtuelle et la capture de trames exacte ; ne qualifie pas ces trames de NMEA 2000 à moins qu'elles ne proviennent d'une source NMEA 2000 légitime et que la licence permette leur interprétation.

## Explique-le en 60 secondes

Explique pourquoi le rejeu est scientifiquement utile mais doit être étiqueté différemment des données GNSS en direct.

## Pour aller plus loin

- [NMEA](../05-protocols/nmea.md)
- [IEC 61162-450/460](../05-protocols/iec-61162-450-460.md)
- [README du rejeu de navigation](https://github.com/Alqaly/lng-carrier-ot-cybersecurity-lab/blob/main/navigation/README.md)
