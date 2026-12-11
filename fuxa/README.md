# Ressources HMI de FUXA

FUXA est épinglé à une version récente et sert de couche HMI/SCADA destinée à l'opérateur.

Le dépôt inclut :

```text
widgets/cargo-operator-display.svg
widgets/pms-operator-display.svg
widgets/propulsion-operator-display.svg
project-skeleton.json
```

## Pourquoi le dépôt ne livre pas de liaisons actives devinées

La HMI finale doit se lier aux **vrais NodeId OPC UA** exposés par les projets OpenPLC après déploiement.

Générer un projet FUXA visuellement complet avec des NodeIds inventés améliorerait la première capture d'écran mais détériorerait le flux de travail d'ingénierie.

## Chemin d'import / d'API

FUXA actuel expose un endpoint REST de projet complet à :

```text
GET  /api/project
POST /api/project
```

L'API exige le jeton d'administrateur authentifié ou la clé API appropriée pour les écritures de projet.

`project-skeleton.json` contient la structure de projet obligatoire au premier niveau et sert de point de départ propre après la mise en service OPC UA.

## Sécurité

Ne pas laisser FUXA en permanence dans une configuration d'entraînement non authentifiée.

Utiliser le réseau des opérateurs pour l'accès à la HMI et maintenir les endpoints de gestion d'ingénierie d'OpenPLC séparés de l'accès normal des opérateurs.
