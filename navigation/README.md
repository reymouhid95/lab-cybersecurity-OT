# Laboratoire de rejeu de navigation

Sans matériel GNSS, la navigation est enseignée grâce au **rejeu de données NMEA enregistrées**.

L'outil recommandé est `gpsfake` de GPSD.

Architecture :

```text
recorded NMEA log
→ gpsfake
→ gpsd
→ client / parser
```

Cela permet à l'apprenant d'étudier :
- les phrases NMEA,
- le statut de fix,
- la position,
- l'heure,
- la vitesse/cap,
- le comportement du parseur.

Le cours ne génère pas une route fictive et ne la présente pas comme un capteur en direct.

## Ajouter votre propre capture plus tard

Avec un récepteur GNSS USB/série :

```bash
gpsd /dev/ttyUSB0
```

Les clients logiciels n'ont pas besoin d'être modifiés.
