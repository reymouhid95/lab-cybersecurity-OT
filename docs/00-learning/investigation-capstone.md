# Capstone : défends la cause, pas le tableau de bord

Ton livrable est un court rapport de cas d'ingénierie qu'un autre lecteur peut
contester et reproduire. Ta question est : **qu'est-ce qui a changé, par quel
chemin, avec quelle conséquence sur le processus, et avec quelle certitude ?**

Prérequis : [le parcours d'apprentissage](learning-journey.md), un labo mis en
service ou un jeu de preuves conservées validé par un instructeur, et le
[carnet de preuves inter-couches](../06-scenarios/cross-layer-evidence-workbook.md).
Ne relie jamais des exercices d'injection de fautes à des navires réels ou à de
l'OT de production.

## Exemple résolu — une explication, pas une preuve d'exécution

Considère ce **cas pédagogique illustratif**, pas un résultat capturé : la
commande de démarrage de la pompe est présente, les retours pompe et vanne sont
vrais, et le débit mesuré est nul. La preuve réseau peut établir qu'une
transaction a eu lieu ; elle ne peut pas, à elle seule, établir que la cargaison
a bougé. Un changement de niveau indépendant peut aider à distinguer un chemin
hydraulique obstrué d'une mesure de débit biaisée.

Une conclusion défendable est « les observations conservées contredisent le
transfert attendu ; compare le changement d'inventaire indépendant avant de
distinguer un obstruement d'une erreur d'instrumentation ». Une conclusion non
étayée est « le paquet prouve une cyberattaque ». Aucune des deux ne devient un
résultat mesuré en apparaissant ici.

## Tour 1 — investigation Cargo guidée

1. Sur la pile mise en service, conserve et vérifie d'abord `EXP-CARGO-NORMAL`.
2. Écris ta prédiction pour `EXP-CARGO-BLOCKED-FLOW` avant d'appliquer la faute
   déclarée. Utilise le [parcours Cargo existant](../course/06-cargo.md) et le
   [scénario d'intégrité processus](../06-scenarios/process-integrity.md).
3. Conserve le PCAP, la chronologie d'état et la chronologie d'alarmes dans le
   run d'expérience. Ne modifie pas les preuves brutes pour les faire coller à
   ta prédiction.
4. Utilise `./labctl evaluate <run-dir>`, puis `./labctl verify-run <run-dir>`.
   Lis les contrôles sémantiques et les métriques indisponibles, pas seulement
   le code de sortie.
5. Explique la contradiction commande → retour → débit. Donne une cause
   alternative et identifie la mesure nécessaire pour l'écarter.

Le répertoire de run est celui affiché par `./labctl new-run EXP-CARGO-BLOCKED-FLOW`.
Les chemins entre chevrons dans ce guide sont des espaces réservés, pas des
commandes shell littérales. Consulte le carnet pour les commandes de capture et
d'observation et conserve leurs sorties.

## Tour 2 — l'accompagnement s'efface

Choisis l'expérience enregistrée de déclenchement de générateur ou de panne de
refroidissement de propulsion du PMS. Cette fois, prépare ta propre séquence
d'événements attendue avant d'ouvrir l'évaluateur. Utilise les références
existantes [PMS](../04-build/pms-module.md) et
[propulsion](../04-build/propulsion-module.md) pour trouver les symboles, les
contrôles de faute et les observations requises.

Pour le PMS, repère une ligne de base générateur-en-ligne, une intervention de
déclenchement, une perte de disjoncteur, une excursion fréquence/blackout et une
conséquence inter-systèmes. Pour la propulsion, repère un fonctionnement
autorisé, une détérioration du refroidissement, une condition de fluide de
refroidissement chaud et l'inhibition ultérieure du moteur. Ne remplace pas une
capture d'alarme par la séquence complète.

Compare les horodatages selon leur `clock` déclarée. Le temps du modèle, le
temps de réception de l'observateur, le temps de la source d'alarme, le temps du
paquet et le temps du historian ne sont pas interchangeables. Si l'alignement
est indisponible, annonce l'ordre incertain plutôt que d'inventer une latence.

## Tour 3 — reconstruction autonome

Fais préparer par un instructeur ou un pair trois vues du **même** run conservé :

| Vue | Preuves disponibles | Question |
|---|---|---|
| Network-only | PCAP, décodage, classification du conduit attendu | Quels messages ont traversé le conduit observé ? |
| Process-only | État modèle/E-S, résidu indépendant, chronologie des alarmes et du historian | Quel comportement physique a changé ? |
| Cross-layer | Les deux vues avec chemins de sources et déclarations de clock | Quelle explication causale survit aux deux vues ? |

Écris une conclusion pour chaque vue avant de révéler la suivante. Garde les
conclusions précédentes intactes. Si tu évalues l'apprentissage ou la performance
d'investigation entre plusieurs personnes, équilibre l'ordre de révélation :
voir la réponse complète d'abord contamine une comparaison network-only
ultérieure. Utilise la même tâche, le même temps imparti et les mêmes règles de
notation pour toutes les vues. Ce plan d'exercice n'établit pas par lui-même
son efficacité.

## Scoring rubric

Chaque critère reçoit 0, 1 ou 2 points. Un pair doit citer une phrase ou un
artefact pour chaque point attribué. Ceci est une grille pédagogique, et non un
examen validé — *not a validated exam*.

| Critère | 0 — non étayé | 1 — partiel | 2 — défendable |
|---|---|---|---|
| Provenance | Aucune source traçable | Chemins sans identité vérifiée | Run/commit, chemins de preuves et résultat d'intégrité conservés |
| Chaîne causale | Ne nomme que les symptômes | Relie certains états | Ordonne l'intervention, la réponse de contrôle et la conséquence |
| Signification protocole | Traite les ports comme une explication | Décode seulement le message | Associe source/fonction/adresse à un symbole et une signification processus |
| Causes alternatives | Déclare une cause comme certaine | Nomme une autre cause | Donne un test de falsification et l'observation manquante |
| Frontières de la revendication | Revendique attaque, sûreté ou nouveauté sans preuve | Mentionne vaguement une limite | Sépare observé, inféré et inconnu, y compris les clocks |

Point de contrôle suggéré du cours : **8/10 sans zéro en provenance ou en
frontières de revendication**. Ce seuil est un choix pédagogique, pas une
certification professionnelle. Conserve les désaccords entre réviseurs au lieu
de les moyenner silencieusement.

## Modèle de rapport de cas

- **Question et prédiction :** écrites avant l'intervention.
- **Source :** commit propre exact, identifiant d'expérience et contexte de mise
  en service.
- **Conditions initiales :** ligne de base normale et ce qui a changé
  intentionnellement.
- **Chronologie :** événement, clock, chemin d'artefact, référence champ/paquet
  et incertitude.
- **Trois explications :** network-only, process-only et cross-layer.
- **Causes alternatives :** un test qui pourrait réfuter l'explication privilégiée.
- **Intégrité :** sorties de l'évaluateur et du vérificateur ; métriques
  indisponibles avec leurs raisons.
- **Score :** points de la grille, justification du réviseur et désaccord non résolu.
- **Transfert :** comment la leçon se rapporte à un système maritime réel, et où
  elle ne s'y rapporte pas.

Garde les preuves et rapports privés sous `evidence/` ; relis et censure avant
de publier n'importe quel artefact. L'empreinte d'un fichier détecte les
changements par rapport à un enregistrement connu. Elle ne prouve pas que les
observations étaient authentiques, indépendantes, ni collectées sur un système
approuvé.

Pour une revendication de recherche ou de publication, complète **les sept
expériences au moins trois fois depuis le même commit propre**, pas trois copies
d'un seul run. Puis réalise l'[acceptation Gates A–G](../04-build/server-acceptance-test.md)
complète et suis les [frontières de revendication expérimentale](../09-research/experimental-claim-boundaries.md).

## Ré-explication et transfert

Conclus le rapport. Explique en 60 secondes ce que tu croyais initialement,
quelle observation t'a fait changer d'avis, et ce qui reste inconnu. Revisite
l'explication aux jours 1, 7 et 21, en mêlant Cargo à un cas PMS ou OPC UA.
Utilise le [registre des sources](../09-research/source-registry.md) pour les
références maritimes et la [méthode d'apprentissage](how-to-use-this-course.md)
pour la justification pédagogique.
