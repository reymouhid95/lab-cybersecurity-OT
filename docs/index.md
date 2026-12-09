# LNG Carrier Virtual Engineering Lab

*Laboratoire virtuel d'ingénierie du méthanier — LNG Carrier Virtual Engineering Lab.*

**Une pompe indique qu'elle tourne. Le flux Cargo a disparu. Peux-tu expliquer
pourquoi ?**

Apprends le processus, pilote le modèle, inspecte le contrôleur et décode le
paquet. Utilise ensuite ces observations pour distinguer une panne d'équipement,
une perte d'alimentation électrique et une mesure trompeuse.

![Processus Cargo avec le réservoir du navire, la pompe, la vanne, le récepteur à terre, l'alimentation électrique et les signaux du contrôleur](assets/visuals/cargo-system.svg)

*Schéma pédagogique du modèle agrégé de ce lab. Ce n'est pas un plan de
tuyauterie de navire ni une capture d'écran opérateur.*

## Quelle pile tourne aujourd'hui ?

Les deux piles vivent dans un seul `docker-compose.yml` :

| Pile | Profil | Démarrée avec | Utilisée pour |
|---|---|---|---|
| Lab M2 OT — OpenPLC, OPC UA, MQTT, Zeek, HMI | aucun (par défaut) | `./scripts/start.sh` | les exercices de protocole, d'analyse de logs et d'architecture du `README.md` à la racine |
| Lab LNG Carrier — cargo, gestion de l'énergie, propulsion, historian, FUXA, alarmes | `vessel` | `./labctl build`, `./labctl up` | les chapitres de ce cours |

`docker compose config --services` ne liste que les services que ton prochain
`docker compose up` démarrerait ; ajoute `--profile vessel` pour voir la pile
vessel. Vérifie-le avant de signaler un service manquant.

Tout ce qui suit décrit la pile LNG Carrier.

## Prendre ses repères

Commence par le [guide visuel](00-learning/visual-guide.md). Il parcourt un
processus, un signal et un paquet. Tu peux le lire sans Docker.

| Ta prochaine étape | Ce que tu feras |
|---|---|
| [Lire et pratiquer](00-learning/learning-journey.md) | Suis le cours et explique chaque point d'étape avec tes propres mots |
| [Installer le lab](04-build/first-run.md) | Clone en sécurité, vérifie les prérequis et ouvre la bonne interface |
| [Lancer la première enquête Cargo](06-scenarios/first-cargo-investigation.md) | Compare commande, retour, flux mesuré et mouvement du niveau de réservoir |
| [Mettre en service la pile complète](04-build/commissioning-orchestrator.md) | Valide PLC, OPC UA, HMI, historian et les preuves d'expérience conservées |

## Ce que tu regardes

Le **site du cours** est une documentation statique. Le **Learning Portal** lit
les API du modèle local et explique leur état. **FUXA** est l'HMI opérateur
séparée et nécessite un binding OPC UA live. Consulte la
[carte des interfaces](04-build/first-run.md#which-page-should-open) avant de
dépanner un écran vide.

Les processus Cargo, PMS et Propulsion sont des modèles pédagogiques
Modelica/FMU dynamiques. OpenPLC exécute la logique de contrôle ; Modbus et
OPC UA sont des implémentations de protocoles réelles. Le matériel maritime
public fournit un contexte de référence, pas l'affirmation que ceci reproduit un
navire particulier.

## Statut de publication

Les vérifications de source et la santé des conteneurs ne prouvent pas un cours
utilisable ni un lab mis en service. Le
[backlog d'expérience apprenant](00-learning/learner-experience-backlog.md)
enregistre les captures d'exécution manquantes, les guides de mise en service
détaillés et la revue par les apprenants. Les
[limites des affirmations expérimentales](09-research/experimental-claim-boundaries.md)
expliquent quelles preuves sont requises avant de rapporter des résultats
d'exécution.

Pour un contexte matériel réel, compare notre modèle logiciel avec les figures 3,
9 et 10 de [l'étude HIL PMS du méthanier de Lee](https://www.mdpi.com/2077-1312/12/7/1236).
Continue avec [l'introduction au navire](01-vessel/lng-carrier-101.md).
