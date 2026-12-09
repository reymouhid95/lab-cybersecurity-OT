# Audit lecteur d'abord — 7 septembre 2026

## Décision et périmètre

Publier et enseigner à partir du dépôt GitHub existant. Ne pas construire un autre
site ni dupliquer le cours Notion. Un rendu local de la documentation est conservé
pour les utilisateurs existants, mais il n'est pas un prérequis pour apprendre ou
exécuter le lab.

Référence de base : `e991c37d27d20a5c8732de0502d8419354d8c70f` (PR #15).
Les 134 tests Python de cette base passent dans l'environnement de revue. Cela n'a
pas empêché les défauts ci-dessous. Le nombre de tests et la présence de documents
n'équivalent pas à un comportement correct, à une clarté pédagogique ni à un
déploiement cible fonctionnel.

Il s'agit d'une **passe de réparation source/configuration/preuve**, pas d'une
certification complète du projet. Aucun exécutable/daemon Docker n'est disponible
dans l'environnement de revue. Aucun dossier cible ni captures d'écran d'exécution
n'ont été fournis pour cette passe.

## Constatations et réparations appliquées

| Constatation | Conséquence | Réparation / couverture de non-régression |
|---|---|---|
| Le README commence par la recherche et l'hébergement facultatif du cours | Le lecteur rencontre des noms inconnus avant de comprendre le processus | Présenter d'abord le déchargement, la dépendance énergétique, les cinq termes et commande/retour/flux ; indiquer que l'hébergement est facultatif |
| Le portail d'apprentissage s'ouvre sur neuf panneaux de référence de même poids | Un apprenant qui découvre le sujet voit des données mais aucune tâche, aucune séquence et aucun point d'arrêt reliés | S'ouvrir sur un démarrage guidé en sept étapes ; placer les panneaux de référence derrière une divulgation progressive ; tester la route par défaut, la navigation et le repli hors ligne |
| La télémétrie absente du modèle est formatée comme zéro ou OFF | Une panne de transport/service peut ressembler à un état de processus réel | Préserver les états `UNKNOWN`, `unavailable` et tiret cadratin ; effacer les valeurs obsolètes du tableau de bord live après un instantané échoué |
| Des documents de démarrage concurrents parlent de chargement/déchargement et donnent des ordres de construction différents | Le lecteur ne peut pas savoir quelle direction physique ou quelle dépendance est visée | Corriger le START-HERE racine vers le déchargement et aligner l'ordre d'acceptation |
| Les contrôles Doctor/preflight vérifient l'installation de Docker mais pas l'accès au daemon | La configuration semble valide alors que la construction ne peut pas contacter Docker | Vérifier `docker info` ; tester un daemon injoignable avec une CLI factice |
| Le build démarre des services sans attente de santé bornée | Un test de fumée immédiat peut entrer en course avec le démarrage | Demander l'attente de santé de Compose avec un délai d'attente de 180 secondes |
| Les lectures d'exception Modbus deviennent des listes vides ; les écritures ne sont pas vérifiées | Une opération de protocole échouée peut se terminer comme une démonstration réussie | Le client vérifié rejette les réponses d'exception ; les lectures courtes échouent ; des fixtures de protocole comportementales |
| La démo Cargo n'exige ni flux ni retour | Les valeurs imprimées peuvent être prises pour un transfert démontré | Exiger un flux mesuré positif plus le retour vanne/pompe ; tenter des commandes neutres en cas d'échec |
| La Gate B exécute Cargo avant PMS et continue après des échecs | Un test Cargo à froid manque de sa précondition énergétique | Établir d'abord le PMS ; vérifier le bus sous tension ; s'arrêter à la première étape de Gate B échouée |
| Les commandes de nouvelle tentative écrasent les artefacts/logs d'une exécution précédente | La panne à l'origine peut être perdue | Le CLI conserve une copie indépendante et complète avant toute mutation, avant run/resume/record/finalize |
| Finalize ne vérifie pas la source actuelle | Des preuves stockées peuvent être acceptées à partir d'une copie modifiée | Vérifier une source figée et propre avant toute écriture de finalisation ; la non-régression refuse une source sale |
| La reprise de la Gate G teste l'existence du fichier de ressource, pas sa validité | Un profil échoué peut devenir une pause manuelle de preuve permanente | Réessayer l'artefact de ressource invalide ; signaler les artefacts enregistrés invalides |
| Les instructions du daemon disent après la mise en service complète | Dépendance circulaire : la Gate G a besoin de la preuve du redémarrage du daemon avant d'être terminée | Installer après un runtime sain et avant le test de redémarrage de la Gate G |

Les fixtures de non-régression se trouvent dans `tests/test_reader_first_audit.py`.
Elles simulent des échecs ; ce ne sont pas des preuves collectées auprès d'un PLC
ou d'un navire.

Vérification locale après réparations : **148 cas de test Python passés**, toutes
les gates source de `./labctl review` passées, construction MkDocs stricte passée,
quinze tests de comportement JavaScript passés, scripts shell modifiés validés par
`bash -n`, et `git diff --check` passé. Le manifeste compte **146 fonctions de
test** ; deux fonctions paramétrées produisent les cas supplémentaires. La
non-régression du manifeste dérive désormais ce nombre au lieu d'asserter un total
codé en dur obsolète.

## Suite : contrat d'affichage des alarmes — 9 septembre 2026

La revue de la base fusionnée de la PR #16 (`3482bb8`) a révélé une non-régression
manquée par le test de fumée du conteneur hors ligne : `alarms/service.py` renvoie
des listes depuis `/alarms`, `/history` et `/catalog`, mais l'adaptateur du portail
n'acceptait que des objets. Des enregistrements d'alarme valides sont donc devenus
des réponses indisponibles. Le tableau de bord traitait alors ces réponses comme
des listes vides et pouvait afficher **No active alarms** (« aucune alarme active »).

La réparation n'accepte une liste d'objets que pour ces trois sources, garde les
résultats indisponibles distincts des listes vides valides, et exerce la vraie
route d'instantané FastAPI avec des fixtures de réponse HTTP en mémoire. Les autres
changements effacent les valeurs obsolètes du tableau de bord après une panne de
transport, préservent les valeurs inconnues au lieu de fabriquer des zéros, et
rendent les chaînes amont via des nœuds de texte au lieu d'une interpolation HTML.
L'interrogation attend chaque réponse avant de planifier la requête suivante, avec
un délai d'attente navigateur borné.

Le [workflow d'alarme opérateur](../04-build/operator-alarm-workflow.md) explique
désormais ce que signifie chaque état indisponible/valide/actif et ce qu'un lecteur
doit vérifier. L'heure de réception dans le navigateur n'est pas une preuve de
fraîcheur amont. Les enregistrements d'Alarm Chronicle ne sont pas équivalents aux
alarmes opérateur FUXA ni au comportement de commande mis en service.

Vérification locale : **153 cas Python et 20 tests JavaScript passés** ; les
contrôles de traçabilité, d'E/S générées, de qualité, de relecture approfondie, de
recherche, de pédagogie, de version et de contrat d'apprentissage passés ;
construction MkDocs stricte et contrôles d'espaces de diff passés. Le manifeste
compte 151 fonctions de test Python (153 cas paramétrés). Un avertissement de
dépréciation tiers Starlette/AnyIO subsiste dans le client de test. Ce sont des
fixtures d'adaptateur/rendu, pas une étude d'utilisabilité navigateur, ni une
certification de sécurité du projet entier, ni des preuves de la pile Docker/PLC
cible. La limite complète d'acceptation du runtime ci-dessous reste inchangée.

## Ce qui a été revu, et ce qui reste ouvert

| Domaine | Couverture dans cette passe | Encore requis |
|---|---|---|
| Entrée/configuration du lecteur | README, START-HERE, première exécution, guide du portail en sept étapes, exercice Cargo, guide des gates, checklist d'acceptation | Un apprenant indépendant suit le chemin révisé et explique la première observation sans aide |
| Lancement du runtime | labctl, preflight, saisie des secrets, définitions de santé/dépendance des processus Compose | Construction sur un hôte Docker neuf, exécution FMU et cohérence d'état |
| Démonstrations de protocole | Gestion des erreurs de connexion/lecture/écriture, observation Cargo, précondition PMS, séquençage Gate B | Comportement réel des appareils, chronométrage et toutes les voies de nettoyage des pannes |
| Preuves d'acceptation | Reprise/finalisation, conservation des tentatives précédentes, nouvelle tentative de ressource, ordre des commandes du dossier | Gates A–G complètes ; vérification indépendante des observations manuelles |
| Enseignement de la recherche | Matrice existante paper-to-code, implémentation résiduelle, limite des revendications ; un exemple de bilan de masse résolu | Revue indépendante de chaque attribution de source et comparaison mesurée à trois conditions |
| Notion | Racine, handoff canonique et entrée de construction comparés avec GitHub | La réécriture/revue chapitre par chapitre reste ouverte ; aucune revendication selon laquelle toutes les pages ont été ré-auditées |
| Sécurité/déploiement | Chemins de démarrage/d'identifiants/de preuve pertinents examinés | Revue du modèle de menaces de chaque service, avis de dépendances, tests de restauration/redémarrage/fidélité réseau |

## La recherche, expliquée par un calcul

L'implémentation résiduelle utilise `tank_area × level_drop / elapsed_model_time`
pour estimer le flux. L'exemple du README, 1250 m² × 0.004 m / 10 s = 0.5 m³/s,
explique pourquoi une valeur de transmetteur de 0.6 m³/s mérite une investigation.
Ce sont des nombres pédagogiques construits, pas de nouveaux résultats
expérimentaux.

La comparaison réseau/processus est motivée par
[Müller, Ziras et Heussen](https://arxiv.org/abs/2202.09352), qui ont évalué des
données combinées sur leur jeu de données. Ce projet n'hérite pas de leur résultat
de performance. Comparer les investigations d'apprenants ne reproduit pas non plus
l'évaluation de leur classifieur entraîné. Un minimum de trois répétitions est un
plancher d'acceptation, pas un calcul de puissance statistique ni une preuve de
nouveauté.

## Prochaine limite d'exécution

1. Revoir cette branche de réparation et ses contrôles avant de l'adopter. Ne pas
   changer la source d'une mise en service cible en cours.
2. Sur un checkout propre, suivre la [première exécution](../04-build/first-run.md),
   en utilisant PMS avant Cargo. Conserver les erreurs et les états ; ne pas
   supprimer les volumes pour réessayer.
3. Compléter les cartes PLC live, l'identité OPC UA, la fraîcheur du historian et
   les liaisons HMI.
4. Conserver 21 exécutions d'expérience vérifiées et les preuves de
   redémarrage/restauration/ressource.
5. Finaliser le dossier. Garder les revendications au niveau de la release candidate
   jusqu'à ce qu'il passe.

Le comportement d'attente de Compose est basé sur la
[référence CLI officielle](https://docs.docker.com/reference/cli/docker/compose/up/).
Des conteneurs sains établissent la disponibilité, pas la fidélité de processus ni
un programme PLC sûr.
