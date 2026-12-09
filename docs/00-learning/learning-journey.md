# Ton parcours d'apprentissage

Commence par le navire. Termine par la défense d'une enquête étayée par des
preuves. Tu n'as pas besoin de Docker pour démarrer. Lis d'abord les chapitres et
réalise les exercices papier ; les exercices live exigent un lab isolé et mis en
service.

Si tu as déjà démarré le lab exécutable avec `./labctl build`, ouvre
**http://127.0.0.1:8500** et réalise d'abord **Guided start**. C'est la vue par
défaut du portail ; elle parcourt un transfert Cargo en sept étapes enchaînées :
processus, énergie, transfert, paquet, biais de capteur, supervision et
re-explication (explain-back). Le portail reste lisible quand la télémétrie du
modèle est indisponible et ne substitue jamais une valeur d'exemple à une valeur
live manquante. Ses notes enregistrées sont un entraînement privé, pas des
preuves de mise en service.

Choisis un chemin ci-dessous. Ta progression reste dans ce navigateur sur cet
appareil. Ne coche un module qu'après avoir tenté sa re-explication sans notes.
C'est un registre d'entraînement, **pas un certificat, une preuve vérifiée ni une
version mise en service**.

<section id="learning-journey" aria-label="Learning journey">
<p>Chargement du parcours d'apprentissage. Si le scriptage ou le stockage est indisponible, utilise la liste des chapitres ci-dessous ; aucun compte n'est nécessaire.</p>
</section>

## Le cours sans scriptage

1. [Définir le projet et ses limites](../course/01-project-orientation.md).
2. [Comprendre le navire connecté](../course/02-lng-carrier-system.md).
3. [Séparer commande, retour et conséquence processus](../course/03-ot-foundations.md).
4. [Tracer l'architecture et les frontières de confiance](../course/04-architecture.md).
5. [Construire et mettre en service sur ton hôte Linux](../course/05-build-and-commission.md).
6. [Expliquer le comportement Cargo avec la physique](../course/06-cargo.md).
7. [Lire les protocoles au niveau des messages](../course/07-protocol-academy.md).
8. [Raisonner des alarmes jusqu'aux décisions de l'opérateur](../course/08-safety-hmi-alarms.md).
9. [Maintenir les affirmations de navigation à l'intérieur des preuves](../course/09-navigation.md).
10. [Défendre une reconstruction multi-couches](../course/10-detection-reconstruction.md).

Le chemin builder se concentre sur la pile Cargo/PMS/Propulsion exécutable. Le
chemin reader exclut délibérément la mise en service live et le projet final
évalué. Le chemin investigator inclut les dix modules. Les chemins filtrent
l'accentuation, pas l'accès. Tu peux ouvrir n'importe quel chapitre à tout
moment ; les prérequis guident la prochaine étape recommandée.

## Une séance d'étude reproductible

**Voir :** inspecte la référence du système réel liée par le chapitre.
**Tracer :** cartographie un signal à travers le code, les E/S et les protocoles.
**Faire :** suis l'exemple détaillé et prédit la prochaine observation.
**Casser :** ne modifie qu'une seule condition déclarée dans le lab isolé.
**Expliquer :** ferme les notes et défends la chaîne causale et une limitation.

Reprends ton explication après environ **1, 7 et 21 jours**. C'est un planning
d'étude pratique, pas un optimum mesuré pour ce cours. Mélange une question Cargo
avec une question PMS, propulsion ou OPC UA. Le
[guide de la mémoire](memory-and-explain-back.md) et `./labctl quiz` fournissent
des amorces. Aucun rappel d'arrière-plan ni aucun suivi n'est activé par cette
page.

## La maîtrise n'est pas une case à cocher

| Jalon | Ce qu'il établit | Ce qu'il n'établit pas |
|---|---|---|
| Point d'étape d'apprentissage | Tu as tenté une explication causale | La compétence indépendante ou la certification |
| Revue automatique des sources | Les contrats testés et les régressions passent | L'opération live du PLC, de l'HMI ou du historian |
| Dossier des portes A–G | Les preuves d'acceptation conservées requises passent leurs contrôles | La sécurité certifiée ou l'authenticité inviolable des observations |
| Expériences répétées | Des exécutions conservées comparables satisfont les contrôles énoncés | La supériorité généralisée ou la nouveauté scientifique |

Termine par le [projet final d'enquête](investigation-capstone.md). Les builders
devraient utiliser le [guide d'installation sûr](../04-build/first-run.md), puis
préserver l'exécution de mise en service exacte et le commit source tout au long
de l'acceptation.

## Le même chemin dans ton terminal

```bash
./labctl learn
./labctl learn show 06
./labctl learn check
```

Le terminal et le site web lisent un contrat d'apprentissage versionné. Les
commandes terminal ci-dessus ne démarrent pas Docker, ne changent pas l'état du
PLC et ne marquent pas la progression comme achevée.
