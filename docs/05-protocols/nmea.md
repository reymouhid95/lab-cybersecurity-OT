# NMEA 0183 et NMEA 2000

## Visite visuelle

Compare les descriptions publiques officielles de la NMEA :

- NMEA 0183: https://www.nmea.org/nmea-0183.html
- NMEA 2000: https://www.nmea.org/nmea-2000.html

**Remarque :** 0183 est une interface série talker/listener tandis que NMEA 2000 est basé sur CAN et multi-appareils. Le lab ne réduit pas volontairement les deux à des « données de navigation UDP ».

Ce sont des technologies différentes.

## NMEA 0183

La NMEA décrit NMEA 0183 comme une interface série à sens unique, d'un talker unique vers un ou plusieurs listeners.

Chemin entièrement logiciel :

```text
recorded NMEA log
→ gpsfake
→ gpsd
→ navigation client
```

La source de données est un flux NMEA enregistré, pas des coordonnées générées à la volée.

C'est un exercice de **replay**.

Avec du matériel plus tard :

```text
GNSS receiver
→ serial interface
→ gpsd
```

## NMEA 2000

La NMEA décrit NMEA 2000 comme un réseau maritime multi-appareils, bidirectionnel et basé sur CAN.

Un exercice entièrement logiciel peut enseigner la mécanique CAN avec SocketCAN, mais ce n'est pas la même chose que de posséder un périphérique NMEA 2000 certifié ni de reproduire la norme sous licence.

Le cours traite donc NMEA 2000 comme :
- référence architecturale,
- leçon CAN/réseautage,
- extension matérielle optionnelle.

## À retenir

**0183 = talker/listener série. NMEA 2000 = réseau multi-appareils basé sur CAN.** Un usage maritime similaire ne signifie pas le même modèle de protocole.

## Explique-le en 60 secondes

Explique pourquoi rejouer un journal NMEA 0183 enregistré (replay) est utile mais ne remplace pas un capteur GNSS vivant.
