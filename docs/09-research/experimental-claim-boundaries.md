# Frontières de revendication expérimentales

## Pourquoi c'est important

Une trace plausible n'est pas un résultat de recherche. Ce projet teste si les preuves inter-couches améliorent la reconstitution ; il ne suppose pas cette conclusion.

## Comparaison requise

Chaque événement contrôlé est reconstitué à partir de trois vues :

1. preuves réseau seulement ;
2. preuves processus/contrôleur sans métadonnées réseau ;
3. preuves combinées réseau, contrôleur, processus, alarmes, historian et dépendances.

La précision de l'ordre des événements et l'exhaustivité de la reconstitution doivent être définies avant l'analyse. Chaque métrique enregistre sa source de preuve, son unité et la sémantique de son horodatage. Une mesure indisponible reste indisponible.

## Répétition et provenance

Utilise `./labctl aggregate-runs` sur les évaluations issues de la même expérimentation et du même commit Git propre. L'agrégateur signale les commits mixtes, les exécutions sales et les répétitions insuffisantes au lieu de les combiner silencieusement. Trois répétions sont le minimum par défaut pour une comparaison candidate ; la conception de recherche peut en exiger davantage après observation de la variance.

## Frontière d'observation OPC UA

L'expérimentation exécutable isole l'attachement du réseau de commande du PLC, préserve le conduit de contrôle Modbus et observe la perte de fraîcheur de publication/historian. Elle ne valide pas le PKI de production, le cycle de vie des certificats, l'autorisation des utilisateurs, chaque politique/mode de sécurité, la conformité formelle ni la résistance aux exploits. `config/opcua-security-boundary.json` fait foi.

## Langage de détection

Tant que des preuves répétées n'existent pas, dis « le projet teste si » ou « la contribution prospective est ». Ne dis pas que la plateforme améliore la détection, prouve la cause racine ou surpasse la surveillance réseau seule. La gate lisible par machine est `config/detection-claims.json`.

## Dossier d'acceptation

L'acceptation du serveur cible exige des artefacts conservés pour les Gates A–G. `./labctl acceptance-dossier` calcule l'empreinte de chaque artefact requis et échoue tant que quelque chose manque. Une case cochée à la main ou une capture d'écran d'un conteneur en bonne santé ne remplace pas ces artefacts.
