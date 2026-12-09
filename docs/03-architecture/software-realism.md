# Réalisme logiciel — Ce que le banc d'essai reproduit

Ceci est un banc d'essai cyber-physique défini par logiciel.

Cette formulation est plus exacte que d'appeler l'ensemble de l'environnement un émulateur unique.

## Le processus est simulé

OpenModelica/FMI calcule l'état dynamique du processus à partir d'équations.

Exemples :
- le niveau de cuve évolue par conservation du volume,
- la pression suit la charge liquide modélisée,
- le débit dépend de l'état pompe/vanne et de la charge en source.

## Le runtime du contrôleur est implémenté

OpenPLC Runtime exécute la logique de contrôle IEC 61131-3 avec une sémantique de cycle de balayage.

## Le protocole est implémenté

Les paquets Modbus TCP sont de vrais messages de protocole échangés entre des points de terminaison logiciels.

OPC UA est servi par le runtime PLC et consommé par un vrai client/collecteur OPC UA.

## Le périphérique I/O est émulé

L'I/O distante virtuelle possède un modèle de données Modbus défini et traduit l'état du modèle de processus en image I/O destinée au contrôleur.

## La navigation sans matériel utilise le replay

Les flux NMEA 0183 enregistrés peuvent être rejoués via les outils GPSD. Le replay conserve de vraies données de phrases capturées mais n'est pas un capteur GNSS en direct.

## L'équipement maritime reste une référence sauf s'il possède son propre modèle exécutable

Le projet n'invente ni la fréquence du générateur, ni le régime moteur, ni la concentration en gaz, ni l'état certifié du lien ship/shore juste pour remplir un tableau de bord.

Un sous-système n'entre dans le laboratoire exécutable que lorsque son comportement possède :

1. un modèle d'état explicite,
2. des interfaces de contrôle/mesure définies,
3. une correspondance de protocole,
4. des critères de vérification,
5. des limitations documentées.


## Le couplage inter-systèmes est modélisé, pas peint sur les tableaux de bord

Le Vessel Coordinator relie des sorties de modèle sélectionnées à des entrées de modèle sélectionnées.

Pour le profil par défaut :

```text
Cargo pump electrical demand → PMS load
PMS bus / Cargo shed state → Cargo power availability
Propulsion auxiliary electrical demand → PMS load
PMS bus → pre-lube auxiliary availability
```

Le couplage est délibérément propre à l'architecture et est décrit dans `vessel/profile.json`.
