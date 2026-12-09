# Méthode réutilisable pour de futurs projets OT

Le méthanier (LNG) est une application d'une méthode de projet réutilisable.

## Étape 1 — choisir le processus

Exemples :
- traitement de l'eau,
- poste électrique,
- cellule de fabrication,
- processus offshore,
- froid de district,
- automatisation de bâtiment.

## Étape 2 — cartographier les fonctions réelles

Rechercher :
- les équipements,
- l'architecture de commande,
- l'instrumentation,
- les protocoles,
- les fonctions de sécurité.

## Étape 3 — construire un modèle de processus dynamique

Ne commence pas par de faux tableaux de bord.

Crée des équations d'état explicites ou un modèle de simulation reconnu.

## Étape 4 — ajouter un runtime de contrôleur réel

Utilise la logique IEC 61131-3 là où c'est approprié.

## Étape 5 — ajouter des E/S fidèles aux protocoles

Exemples :
- Modbus,
- OPC UA,
- DNP3,
- IEC 60870-5-104,
- IEC 61850,
- BACnet,
- Profinet,
- CAN/J1939.

N'utilise que des protocoles qui ont du sens pour le système cible.

## Étape 6 — ajouter le historian et l'HMI

Chaque point doit avoir une provenance de données.

## Étape 7 — ajouter le modèle réseau/sécurité

Zones, conduits, accès à distance, surveillance.

## Étape 8 — créer une visite de l'opération normale

L'apprenant doit pouvoir expliquer le processus avant tout scénario de panne.

## Étape 9 — créer des scénarios de panne/enquête

Corréler :
- la commande,
- le protocole,
- le retour,
- le processus,
- la chronologie.

## Étape 10 — revue récursive

Vérifier :
- théorie ↔ code,
- code ↔ protocole,
- protocole ↔ processus,
- processus ↔ visuels,
- visuels ↔ sources,
- visite ↔ sortie réelle.
