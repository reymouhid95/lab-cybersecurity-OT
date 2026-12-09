# Porteur LNG 101

Un porteur LNG est un système industriel flottant dont la mission dépend de plusieurs domaines qui interagissent.

## Visite visuelle

Utilise le matériel officiel Kongsberg K-Chief 600 pour inspecter une référence réelle d'automatisation marine distribuée : https://www.kongsberg.com/globalassets/kongsberg-maritime/km-products/product-documents/k-chief-600-marine-automation-system/

**À remarquer :** Operator Stations, Distributed Processing Units, I/O distantes, séparation process/réseau et gestion des alarmes. **Correspondance lab :** nos domaines sont des modèles pédagogiques séparés reliés par des conduits explicites. **Limite :** la topologie réelle du navire/du fournisseur varie.

## Cargo

Le système de Cargo gère le transfert LNG et surveille les conditions liées au confinement.

Points pédagogiques :
- le niveau des réservoirs,
- la pression,
- la température,
- les pompes de cargo,
- les vannes,
- le gaz de sillage,
- la séquence de chargement/déchargement,
- l'arrêt d'urgence.

## Énergie électrique

Le navire produit et distribue sa propre énergie électrique.

Points pédagogiques :
- les générateurs,
- les tableaux électriques,
- l'état du bus,
- la protection,
- le délestage,
- la récupération après blackout.

## Machinerie et propulsion

Le moteur principal ou le système de propulsion dépend de la machinerie de support.

Points pédagogiques :
- l'huile de lubrification,
- le refroidissement,
- l'alimentation en gaz de carburant,
- le RPM,
- la disponibilité,
- les permissifs.

## Sécurité

Les fonctions de sécurité réagissent à des conditions dangereuses et ne doivent pas être confondues avec le contrôle de process ordinaire.

Points pédagogiques :
- Fire & Gas,
- l'arrêt d'urgence,
- les chemins de protection indépendants,
- les conditions de réarmement après trip.

## Pont et navigation

Les systèmes de navigation produisent la position, le cap, la vitesse, le route, la profondeur et d'autres données.

Points pédagogiques :
- NMEA 0183,
- NMEA 2000,
- les interfaces Ethernet IEC 61162,
- la plausibilité des données,
- le temps de confiance.

## Navire/terminal

Le transfert de cargo dépend de la coordination entre le navire et le terminal.

Les recommandations SIGTTO décrivent des systèmes ESD reliés et les essais de liaison navire-terminal pour le transfert de gaz liquéfié.

## Conséquence cybersécurité

Un événement réseau compte à cause de la fonction opérationnelle qu'il y a derrière.

La bonne question n'est pas seulement :

> Quelle adresse IP a changé ?

Elle est aussi :

> Quelle fonction du navire cette donnée ou cette commande peut-elle influencer ?

## À retenir

**SHIP = Cargo + Power + Machinery + Safety + Navigation + Human/Engineering interfaces.** Un événement cyber ne compte que si tu peux dire quelle fonction opérationnelle il peut influencer.

## Explique-le en 60 secondes

Explique pourquoi un porteur LNG doit être traité comme un système de systèmes plutôt que comme un seul « OT network ».
