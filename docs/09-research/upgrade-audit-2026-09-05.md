# Audit apprentissage et livraison « evidence-first » — 5 septembre 2026

## Périmètre et référence de base

Référence de base : `9ca3e306c1dc1ca64b510c3f58e44f69d6ccace0`. Le handoff
canonique Notion, la racine et le contrat pédagogique ont été comparés à ce
checkout. Ses 103 tests Python et ses portes récursives passaient en local avant
l'édition.

Il s'agit d'un **audit d'ingénierie ciblé** de la vérification des preuves, de
l'agrégation, de la conservation en mise en service, de la configuration, de
l'apprentissage et de la livraison du site. Ce n'est ni une indépendante de
sécurité sur le projet entier, ni une évaluation des commandes maritimes, ni une
attestation de vulnérabilités d'image, ni une preuve de nouveauté de la recherche.

## Constatations et réparations

| Constatation | Conséquence | Réparation |
|---|---|---|
| Des index vides pouvaient passer la vérification | Aucune preuve ne pouvait être appelée vérifiée | Jeu d'artefacts exigé exact et analyse en mode fail-closed |
| Les sémantiques de métadonnées et d'évaluation n'étaient pas revérifiées | Des résultats édités pouvaient échapper aux contrôles de hachage | Hachage des métadonnées plus ré-évaluation causale en lecture seule |
| Les chemins imbriqués étaient réduits à des noms de fichiers | Des chemins personnalisés valides pouvaient échouer la vérification | Préserver les chemins de preuve relatifs à l'exécution |
| Un débit nul passait par une valeur par défaut « valeur manquante » | Une observation réelle de non-débit pouvait échouer | Préserver le zéro comme observation valide |
| L'agrégation faisait confiance aux indicateurs de succès et aux exécutions en double | Comptages de répétition gonflés | Vérifier les entrées ; dédupliquer les chemins et les identités de métadonnées |
| Des fichiers de preuve génériques satisfaisaient les contrôles manuels du dossier | Le hachage confondu avec la couverture de preuve | Libellés exacts, opérateur/observation et contrôles automatiques de commandes |
| Les preuves expérimentales complètes restaient externes au dossier | L'acceptation ultérieure dépendait de chemins externes mutables | Conserver les répertoires complets de référence/d'exécution répétée vérifiés |
| Configuration des secrets par copie et édition | Des identifiants existants pouvaient être écrasés | Création privée exclusive ; préserver les fichiers existants |
| Aucun contrat de parcours d'apprentissage partagé | Peu de guidance au-delà de l'ordre des chapitres | Prérequis, pratique, points de contrôle et trois parcours d'apprenant |
| Aucun conteneur de site autonome | Le cours public et le lab privé pouvaient être confondus | Image statique uniquement avec contexte en liste blanche et projet Compose isolé |
| La page de démarrage disait chargement | Écart avec le profil de déchargement du navire | Aligner la description opérationnelle |

## Compatibilité des preuves

Le schéma 2 de l'index d'expérience lie `run.json`. La vérification n'upgrade pas
silencieusement les index hérités. Préserver les anciennes preuves et leur source
d'origine ; ré-évaluer explicitement une copie si nécessaire, en enregistrant qu'il
s'agit d'une ré-analyse, pas d'une nouvelle exécution.

Le schéma 2 du plan de mise en service utilise le libellé `baseline-run` pour le
répertoire complet de l'expérience normale. Une nouvelle source exige une nouvelle
mise en service. Ne pas re-libeller d'anciens artefacts d'acceptation. Conserver 21
copies complètes d'expériences dans les preuves d'acceptation demande de l'espace
disque supplémentaire.

## Vérification

La PR d'upgrade et ses exécutions CI identifient le commit finalement testé. La
vérification couvre les non-régressions Python, les tests DOM-adapter JavaScript,
la construction MkDocs stricte, le contrat d'apprentissage, les portes récursives
existantes et un job séparé de construction/HTTP smoke du conteneur de cours.

L'environnement d'édition ne dispose d'aucun exécutable ni daemon Docker : **aucune
exécution locale de conteneur ni acceptation OT complète ne sont revendiquées**. Des
contrôles visuels et d'accessibilité réels sur navigateur/clavier/mobile n'ont pas
été réalisés ; les tests DOM-adapter ne sont pas ces contrôles.

## Travail d'acceptation restant

- Exécuter les gates live PLC, Modbus, OPC UA, FUXA, historian,
  redémarrage/restauration et ressources.
- Conserver les sept expériences au moins trois fois chacune depuis un commit
  propre ; préserver les distinctions d'horloge et les métriques indisponibles,
  puis chercher une reproduction indépendante.
- Revoir les observations manuelles : les hachages détectent des changements, pas
  l'authenticité de l'observation.
- Résoudre les empreintes d'images, inventorier les dépendances et scanner les
  images réelles de la release. Les tags de base et les dépendances Python
  transitives ne sont pas complètement immuables.
- Vérifier l'accessibilité et la réutilisation visuelle/référence sur un vrai
  navigateur avant la publication du site.
- Collecter des données apprenant/comparateur avant de revendiquer l'efficacité,
  la supériorité ou la nouveauté.

Voir le [parcours](../00-learning/learning-journey.md), le
[capstone](../00-learning/investigation-capstone.md), la
[première exécution](../04-build/first-run.md) et le
[guide site/Docker](../04-build/website-and-docker.md).

Références d'implémentation : [configuration MkDocs](https://www.mkdocs.org/user-guide/configuration/),
[exclusions de contexte de build Docker](https://docs.docker.com/build/concepts/context/)
et l'[image nginx officielle](https://hub.docker.com/_/nginx).
Ces références soutiennent des choix d'implémentation, pas une validation en runtime.
