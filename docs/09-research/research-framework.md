# Question de recherche et méthode d'essai

## Version en langage clair

Ce projet teste une seule idée principale :

> Quand un événement OT à bord de navire est ambigu, le fait de regarder
> ensemble le processus physique, l'état du contrôleur et les preuves réseau
> aide-t-il un apprenant à reconstituer ce qui s'est passé mieux que le simple
> examen du trafic réseau ?

Le projet **ne** dit **pas** encore que la réponse est oui. Cela demanderait des
exécutions répétées et une comparaison déclarée. Le dépôt fournit
actuellement le banc d'essai, les interventions de vérité terrain, le format de
preuve et la méthode de notation nécessaires pour le tester.

Le cas motivant est volontairement simple à énoncer et difficile à diagnostiquer :

> **La pompe Cargo indique qu'elle tourne, mais le débit est nul. Pourquoi ?**

Les explications possibles incluent un chemin de transfert bloqué, une mesure de
débit biaisée, une perte d'alimentation électrique, une panne de commande ou un
trou dans les preuves. L'apprenant doit séparer ces explications à l'aide
d'observations qui peuvent se contredire.

## Pourquoi le projet est construit ainsi

La traduction exacte de l'article vers la conception est documentée dans
[Ce que la recherche a changé](research-to-model-matrix.md). En résumé :

| Résultat de recherche | Choix de projet qu'il a entraîné |
|---|---|
| Les systèmes maritimes connectés doivent être étudiés comme un système de systèmes | Coupler la disponibilité du Cargo et de la machinerie à l'état du PMS |
| Les scénarios de cyber-range doivent partir des actifs, des fonctions et des dépendances | Commencer le cas intégré par l'alimentation électrique, pas par un attaquant fictif |
| Les bancs d'essai maritimes virtuels peuvent être modulaires et visibles au niveau protocole | Utiliser des services remplaçables et conserver de vraies preuves Modbus |
| Les exercices de validation du PMS d'une mécanique LNG nomment des fonctions opérationnelles | Rendre observable le partage de charge, le démarrage du générateur, le blackout et le shedding |
| Les caractéristiques cyber-physiques peuvent ajouter des informations au-delà des caractéristiques réseau | Comparer les conditions réseau seul, processus seul et inter-couches |
| Le comportement attendu du processus peut révéler une incohérence de capteur | Comparer le débit Cargo rapporté au bilan de masse des cuves |

Ces choix sont imposés par
[`research-translation.json`](research-translation.json), pas laissés sous
forme de liste de citations.

## Questions de recherche

### RQ1 — Le modèle logiciel peut-il produire une dépendance causale réelle ?

Si la production d'énergie est perdue, l'état du PMS change-t-il en premier,
puis la disponibilité du Cargo ou de la machinerie dépendante change-t-elle
ensuite ? Une réponse satisfaisante exige une chronologie ordonnée et conservée
— pas une capture d'écran de deux valeurs basses.

### RQ2 — La condition de preuve change-t-elle la qualité de la reconstitution ?

Donne le même événement à un apprenant dans trois conditions :

1. preuves réseau seulement ;
2. preuves processus/contrôleur seulement ;
3. les deux jeux de preuves ensemble.

Note l'ordre correct des événements, les conclusions étayées par les preuves et
l'incertitude identifiée. Ne note pas la confiance, le vocabulaire ni le soin
mis à rédiger la réponse.

### RQ3 — Un contrôle physique indépendant peut-il révéler une mauvaise mesure ?

Pour le transfert du Cargo, estime le débit à partir de l'évolution du niveau de
la cuve source :

\[
\hat{Q}_k = A\frac{h_{k-1}-h_k}{t_k-t_{k-1}}
\]

Compare cette estimation au débit mesuré :

\[
r_k(\%) = 100\frac{Q_k-\hat{Q}_k}{\max(|\hat{Q}_k|,\epsilon)}
\]

Le seuil actuel de 20 % est un choix pédagogique. Il ne doit pas être décrit
comme une limite d'alarme validée pour le navire.

### RQ4 — Une autre personne peut-elle reproduire la conclusion ?

Un résultat n'est reproductible que si l'exécution enregistre son commit source,
l'état de l'arbre sale, l'intervention, les artefacts requis, les horodatages,
le calcul de la métrique et les empreintes des artefacts. Les seuls indicateurs
de `run.json` et les captures d'écran ne constituent pas une preuve.

## Ce que teste chaque expérience enregistrée

| Expérience | Question à laquelle elle répond | Observation causale requise | Ce qui ferait échouer l'exécution |
|---|---|---|---|
| `EXP-CARGO-NORMAL` | Un transfert valide produit-il une ligne de base cohérente ? | retour de valve/pompe, montée du débit, descente du niveau source et demande dans l'ordre attendu | preuves de processus ou de paquets manquantes ; ordre incohérent |
| `EXP-CARGO-BLOCKED-FLOW` | Une commande et un retour sains peuvent-ils coexister avec un débit nul ? | pompe en marche et commande de chemin ouvert avec effondrement du débit physique | l'évaluateur n'accepte qu'une commande ou un paquet |
| `EXP-CARGO-SENSOR-BIAS` | Le bilan de masse peut-il contredire un signal de débit biaisé ? | biais déclaré et un résidu franchissant le seuil pédagogique | aucune estimation indépendante dérivée du niveau |
| `EXP-PMS-GEN-TRIP` | Un événement de production se propage-t-il à travers les domaines ? | trip → perte de disjoncteur → excursion → conséquence en aval | toute étape requise est absente ou hors ordre |
| `EXP-PROP-COOLING-FAULT` | Une détérioration du refroidissement atteint-elle l'action de protection ? | température du fluide de refroidissement élevée, suivie d'un inhibit moteur visible au PLC | haute température sans inhibit ultérieur |
| `EXP-UNEXPECTED-MODBUS-SOURCE` | Une connexion peut-elle être jugée vis-à-vis de la politique déclarée ? | tuple d'extrémité observé comparé à `security/conduits.json` | la classification n'a pas d'enregistrement réseau conservé |
| `EXP-OPCUA-STALE-CARGO` | La perte de supervision peut-elle être séparée de la perte de contrôle ? | chemin historian périmé alors que le trafic Modbus du Cargo vérifié continue | étendue de la panne ou continuité du contrôle non prouvée |

## Le protocole de comparaison

Utilise la même exécution préparée, la même formulation de tâche, le même temps
imparti et la même grille de notation pour toutes les conditions de preuve.
Aléatorise ou équilibre l'ordre des conditions quand le même apprenant réalise
plus d'une condition. Conserve l'expérience OT préalable.

Pour chaque réponse, note :

- événement initiateur identifié ;
- ordre des événements correct ;
- chaque conclusion liée à un artefact ;
- explications concurrentes éliminées par les preuves ;
- incertitude restante exprimée ;
- temps écoulé jusqu'à une conclusion défendable.

Le plan de mise en service actuel exige au moins trois exécutions runtime
répétées par expérience. C'est suffisant pour tester la répétabilité de
l'appareil ; ce n'est pas automatiquement un échantillon d'étude sur apprenants
suffisant. Toute revendication publique d'efficacité exige un échantillon et un
plan d'analyse justifiés séparément.

## Exécuter et conserver une expérimentation

Crée l'exécution avant de collecter les preuves :

```bash
./labctl new-run EXP-CARGO-BLOCKED-FLOW
./labctl observe 60 evidence/runs/<run-dir>
./labctl capture cargo modbus evidence/runs/<run-dir> --duration 20
./labctl zeek cargo evidence/runs/<run-dir>/cargo-modbus.pcap evidence/runs/<run-dir>/zeek
./labctl conduit-check cargo evidence/runs/<run-dir>/zeek/conn.log evidence/runs/<run-dir>/conduit-classification.json
./labctl evaluate EXP-CARGO-BLOCKED-FLOW evidence/runs/<run-dir>
./labctl verify-run evidence/runs/<run-dir>
```

Pour le test de biais de capteur du Cargo :

```bash
./labctl cargo-residual evidence/runs/<run-dir>/cargo-state.jsonl
```

Pour le test de chemin de supervision du Cargo :

```bash
./labctl hist-fresh cargo --threshold 5 --out evidence/runs/<run-dir>/freshness-before.json
./labctl opcua-outage cargo start --out evidence/runs/<run-dir>/opcua-outage.json
./labctl capture cargo modbus evidence/runs/<run-dir> --duration 8
./labctl hist-fresh cargo --threshold 5 --out evidence/runs/<run-dir>/freshness-after.json || true
./labctl opcua-outage cargo restore --out evidence/runs/<run-dir>/opcua-outage.json
./labctl evaluate EXP-OPCUA-STALE-CARGO evidence/runs/<run-dir>
./labctl verify-run evidence/runs/<run-dir>
```

## Règles de preuve et d'horodatage

`./labctl new-run` enregistre le commit Git, l'origine, l'état de l'arbre sale
et l'empreinte du manifeste de livraison. L'observateur enregistre le moment où
il a reçu chaque état, tout en conservant séparément le `time_s` du modèle ou
l'horodatage source. L'évaluateur résout les vrais fichiers, valide leurs
formats et calcule les empreintes des artefacts requis.
`./labctl verify-run` détecte les preuves manquantes ou modifiées.

Ne traite pas silencieusement le temps de l'observateur comme le temps du PLC,
le temps du modèle comme le temps des paquets, ou un booléen dans `run.json`
comme la preuve qu'un événement s'est produit.

## Frontière de revendication actuelle

Le projet peut actuellement dire :

- il implémente une méthode reproductible pour collecter les preuves de
  processus, de contrôleur et de réseau ;
- il teste si les preuves inter-couches améliorent la reconstitution ;
- son code source et ses contrôles statiques passent quand la CI est verte.

Il ne peut pas encore dire :

- l'analyse inter-couches améliore ou surpasse la surveillance réseau seule ;
- le lab prouve la cause racine ou empêche les attaques ;
- son détecteur a des performances opérationnelles ;
- il reproduit une mécanique LNG, une installation HIL ou une conception
  approuvée par un classe.

Ces affirmations restent bloquées tant que la mise en service de la machine
cible, les preuves d'expérimentation répétées et l'étude de comparaison ne les
étayent pas.
