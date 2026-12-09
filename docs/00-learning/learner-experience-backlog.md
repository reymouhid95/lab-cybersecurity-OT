# Expérience apprenante : ce qui reste à travailler

## Correction de la revue — 6 septembre 2026

L'évaluation de publication précédente était trop large. Les portails
automatisés vérifiaient la présence des fichiers/liens, les sections de chapitre
déclarées et les contrats de source. Ils n'établissaient pas qu'un newcomer
pouvait comprendre les diagrammes, installer le labo ou mener une investigation
utile. Le nombre de tests n'est pas une mesure de la qualité d'enseignement.

Cette passe répare l'expérience d'entrée : un README/page d'accueil illustré,
un guide visuel processus/signal/paquet, la mise en place d'un checkout neuf ou
existant, une leçon Cargo résolue sur le registre, et une première investigation
avec observations attendues et procédure de récupération. Ces changements n'ont
pas encore été soumis à un essai d'apprenant indépendant ni exécutés sur une
machine cible.

## Travail restant et critères d'acceptation

| Priorité | Livrable | C'est terminé quand |
|---|---|---|
| P0 | Dérouler la mise en place sur une cible Linux de référence propre | Chaque commande est exécutée dans l'ordre ; OS, ressources, empreintes d'images, erreurs et résolutions sont conservés ; quelqu'un atteint son premier signal expliqué |
| P0 | Captures d'écran de mise en service OpenPLC annotées | Cargo, PMS et Propulsion montrent chacun l'import réel du projet, le mapping E/S, le déploiement et l'état en ligne, avec les versions runtime/éditeur vérifiées |
| P0 | Parcours FUXA et historian | Un opérateur peut suivre des captures réelles, de la découverte des NodeId en direct jusqu'à un signal HMI lié et une courbe Grafana correspondante, y compris la récupération de données obsolètes |
| P0 | Investigation d'exemple publiée et complète | Un run accepté a un PCAP censuré, une chronologie modèle/contrôleur, des alarmes, une courbe et une conclusion motivée ; le commit source et la provenance de capture accompagnent chaque image d'exécution |
| P1 | Revue d'enseignement chapitre par chapitre complet | Chaque chapitre a un visuel réel lisible, un exemple résolu avec explication, une pratique pertinente et une justification de la réponse ; un lien vers une figure externe ne suffit pas |
| P1 | Leçons interactives sur les signaux et le balayage PLC | Les apprenants prédisent les effets de la mise à l'échelle, du décalage et de l'ordre de balayage, changent une entrée et reçoivent un retour explicatif ; les calculs illustratifs sont étiquetés |
| P1 | Premières investigations PMS et Propulsion | Chacune a des prérequis, des actions exactes, des observations nommées, un exemple paquet/signal, une récupération et un dépannage à la profondeur de l'exercice d'entrée Cargo |
| P1 | Contexte visuel maritime réel | Les photos embarcées/navire ou figures d'équipement sous licence ont une attribution et expliquent leur relation au modèle pédagogique ; les permissions de lien seul restent des liens |
| P1 | Revue d'utilisabilité desktop/mobile | Les captures montrent des diagrammes lisibles, une navigation/copie de code/recherche fonctionnelles et aucun débordement horizontal de la page ; les newcomers trouvent la mise en place dès le premier écran |
| P1 | Essai d'apprenant indépendant | Un apprenant qui ne connaît pas le dépôt réalise le premier exercice sans aide non documentée ; ses points de confusion deviennent des correctifs |

## Règles de preuve visuelle

Les nouveaux SVG processus, signal et paquet sont des figures explicatives
originales sous la licence du dépôt. Les exemples numériques de paquet/de débit
sont construits, pas collectés depuis une cible en fonctionnement. Ils peuvent
enseigner la signification des protocoles mais ne peuvent pas prouver la mise en
service.

Les images d'exécution doivent indiquer le service/outil source, l'heure de
capture, le run et le commit source, plus une revue de censure. Garde les
captures brutes privées jusqu'à leur revue. Voir la
[politique de provenance des images](../09-research/visual-source-registry.md) et
les [frontières expérimentales](../09-research/experimental-claim-boundaries.md).

Un aperçu illustré du cours peut être partagé pour revue. Déclarer le cours
complet ou le labo mis en service exige le travail inachevé ci-dessus et le
[processus d'acceptation serveur](../04-build/server-acceptance-test.md).
