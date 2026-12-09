# Première exécution sûre

Ton premier objectif est concret : **ouvrir la bonne interface et observer un signal Cargo changer pour une raison explicable**. Complète une route à la fois.

Tu peux lire ce guide entier sur GitHub. Les deux sections d'aperçu du cours sont facultatives ; pour exécuter le lab, va de **Obtenir un checkout** à **Préparer l'hôte du lab**.

Il y a deux jalons différents :

| Jalon | Ce qui fonctionne | Ce qui ne découle pas de cela |
|---|---|---|
| Premier exercice de processus | Les modèles et les E/S logiciels tournent ; un client pédagogique commande la pompe directement | Le PLC, la HMI opérateur et l'historian ne sont pas encore mis en service |
| Mise en service complète | Les contrôleurs, les affichages, l'historique, les expériences et la reprise ont des preuves de réussite conservées | La simulation n'est toujours pas un vrai navire ni un système de sécurité certifié |

N'exécute pas tous les blocs de commandes de cette page aveuglément. Choisis un checkout neuf ou existant, prépare l'hôte, puis choisis une session d'apprentissage ou une acceptation formelle.

## Quelle pile tourne aujourd'hui ?

Les deux piles vivent dans le même `docker-compose.yml` :

- le **lab OT M2** (OpenPLC, OPC UA, MQTT, Zeek, HMI) n'a pas de profile et démarre
  avec `./scripts/start.sh` (ou `make start`) ;
- les **services vessel** utilisés par `./labctl build`, `./labctl smoke`,
  `./labctl demo` et `./labctl commission` portent le profile `vessel`.
  `./labctl up` démarre les deux piles ; un simple `docker compose up` ne démarre que le lab M2.

Vérifie ce que le checkout courant démarrerait avant de signaler un service manquant :

```bash
docker compose config --services                  # default: the M2 lab
docker compose --profile vessel config --services # plus the vessel stack
```

La première exécution crée aussi un `.env` privé (identifiants locaux aléatoires, mode
`0600`) car les services historian du navire exigent des valeurs explicites.

Tout ce qui suit décrit la route complète de mise en service du navire.

## Obtenir un checkout

Pour une nouvelle installation, exécute ceci depuis le dossier où tu gardes tes projets :

```bash
git clone https://github.com/Alqaly/lng-carrier-ot-cybersecurity-lab.git
cd lng-carrier-ot-cybersecurity-lab
git status --short
```

La dernière commande ne devrait rien imprimer. Toutes les commandes ci-dessous s'exécutent depuis ce répertoire du dépôt, sauf indication contraire d'une étape.

### Checkout existant avec modifications locales

Si un pull signale que `deploy/preflight.sh` serait écrasé, répéter `git pull` ne peut pas résoudre le problème. `git stash pop` ne crée pas de stash.

La façon la plus simple de lire/réviser les nouvelles sources tout en préservant chaque ancien fichier est un checkout séparé. Depuis le répertoire de ton dépôt existant :

```bash
cd ..
git clone https://github.com/Alqaly/lng-carrier-ot-cybersecurity-lab.git lng-carrier-review
cd lng-carrier-review
git status --short
```

Si cette destination existe déjà, choisis un nom non utilisé. Ton dossier d'origine, tes modifications, ton `.env` et l'état FUXA restent à l'emplacement d'origine. Cela ne **migre** pas un déploiement existant. Ne démarre pas un second lab complet à côté d'un lab en cours : les ports de l'hôte entrent en conflit, et les volumes nommés ne sont pas copiés par Git. Utilise
[la sauvegarde et la récupération](backup-and-recovery.md) pour mettre à jour une instance mise en service.

Un checkout existant propre sur `main` peut utiliser `git pull --ff-only origin main`.
Une mise à niveau nécessite une nouvelle exécution de mise en service au nouveau commit ; préserve les anciennes preuves.

## Lire le cours avec Docker

Prérequis : Git, Docker, Compose v2 et un daemon joignable. Vérifie-les d'abord :

```bash
docker compose version
docker info
./labctl docs up
```

Ouvre **http://127.0.0.1:8088** sur l'hôte qui exécute Docker.
Tu devrais voir le titre du cours, une illustration de processus Cargo et des liens vers le guide visuel.
Cette route n'a besoin d'aucun `.env` de lab, de projet PLC ni d'identifiants HMI.
Pour arrêter le cours : `./labctl docs down`.

## Lire le cours sans Docker

Utilise Python 3.12 ou 3.13 avec support venv ; ceux-ci correspondent aux familles build/CI du cours.
Sur Kali/Debian/Ubuntu, les outils de base peuvent être installés avec :

```bash
sudo apt update
sudo apt install git python3 python3-venv curl
```

Depuis le dépôt :

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-docs.txt
python -m mkdocs serve --dev-addr 127.0.0.1:8000
```

Ouvre **http://127.0.0.1:8000**. Garde ce terminal ouvert ; Ctrl-C arrête l'aperçu.
Un site web navigateur est maintenant disponible, mais les modèles de processus ne tournent pas.
Commence par le [guide visuel](../00-learning/visual-guide.md).

## Préparer l'hôte du lab

Le déploiement de référence est Linux avec Docker Engine, Compose v2 et systemd.
OpenPLC Editor et Wireshark sont nécessaires pour les travaux de contrôle/paquets ultérieurs, pas simplement pour lire le cours.
Le dimensionnement matériel n'est toujours pas mesuré : téléchargement d'images, compilation FMU et preuves conservées
nécessitent de la mémoire/disque disponible. Enregistre la consommation réelle pendant la mise en service cible.

Si Docker est absent, suis les instructions officielles pour ton hôte :
[Kali](https://www.kali.org/docs/containers/installing-docker-on-kali/),
[Debian](https://docs.docker.com/engine/install/debian/) ou
[autres distributions Linux](https://docs.docker.com/engine/install/).
Utilise une seule source de paquets de manière cohérente. Ce projet exige `docker compose` v2 ;
l'exécutable plus ancien `docker-compose` est insuffisant.

Pour les permissions du socket Docker, utilise le
[guide post-install Linux officiel](https://docs.docker.com/engine/install/linux-postinstall/).
L'appartenance au groupe Docker accorde des privilèges de niveau root sur l'hôte ; ne rends pas le socket accessible en écriture à tous.
Après avoir changé l'appartenance au groupe, déconnecte/reconnecte-toi et vérifie `docker info` sans sudo.

Crée/active l'environnement de révision si tu ne l'as pas déjà fait :

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-ci.txt -r requirements-docs.txt
./labctl review
./labctl doctor
docker info
```

**Continue quand :** la révision passe, doctor trouve les outils et atteint le daemon
Docker, et `docker info` renvoie les informations du serveur. Si cela échoue, répare le daemon
ou ton accès avant de construire ; une simple chaîne de version Docker ne suffit pas.

Initialise les identifiants privés :

```bash
./labctl setup
./labctl preflight
```

La configuration crée un `.env` privé avec des identifiants aléatoires, mode `0600`, et le valide.
Un fichier existant est préservé octet pour octet. Elle ne fait pas tourner les identifiants dans les volumes
InfluxDB/Grafana initialisés. Si la validation échoue, modifie localement le fichier privé existant
et exécute `./labctl secrets-check`. Ne recopie pas un fichier d'exemple par-dessus des identifiants fonctionnels.

## Démarrer la couche processus et E/S

Pour une session d'apprentissage, exécute :

```bash
./labctl build
./labctl smoke
```

Build compile les trois FMU et démarre les services de processus, E/S, coordinateur, alarmes et portail.
Une FMU est le modèle de processus compilé que le runtime Python exécute. Build attend
désormais jusqu'à 180 secondes que les services démarrés deviennent running/healthy ; c'est
un délai d'attente de disponibilité, pas une durée totale garantie de téléchargement/compilation. S'il
expire, conserve le contenu et inspecte les journaux des services. Ne supprime pas les volumes.
**Continue quand :** smoke rapporte Cargo, PMS, Propulsion et Vessel PASS.
Ouvre le portail pédagogique sur **http://127.0.0.1:8500**. Il démarre sur **Guided
start**, pas sur un mur de tableaux de bord. Suis les sept étapes dans l'ordre. Chaque
étape explique la couche courante, donne une action d'apprentissage sûre, nomme
l'observation attendue et fournit une branche de dépannage. Le portail n'envoie
pas de commandes de contrôle ; les commandes qui y sont affichées doivent être exécutées délibérément dans un
terminal du dépôt sur le lab isolé.

La session guidée établit l'alimentation PMS avant de demander le flux Cargo puis relie
le résultat à la
[première investigation Cargo](../06-scenarios/first-cargo-investigation.md).
Les valeurs en direct indisponibles restent étiquetées indisponibles plutôt que d'être rendues
comme zéro ou OFF.

Pour l'acceptation formelle, choisis `./labctl commission start` à la place de la
route build/demo individuelle. Il exécute les Gate A/B avec journaux conservés, puis exige
des preuves PLC en direct. Conserve son répertoire d'exécution imprimé et utilise
[status/resume/record](commissioning-orchestrator.md).
Une pause de preuve manuelle est attendue ; ce n'est pas un résultat de mise en service complet.
La Gate B établit l'alimentation PMS avant de tester Cargo et s'arrête à la première étape
échouée. Une démo Cargo réussie exige un débit mesuré positif conjointement aux
retours vanne-ouverte et pompe-en-marche ; une liste de registres vide imprimée n'est pas un succès.

## Quelle page devrait s'ouvrir ?

| Interface | URL locale | Quand disponible | Ce que tu devrais voir |
|---|---|---|---|
| Cours Docker | http://127.0.0.1:8088 | Après `docs up` | Leçons statiques, images et recherche |
| Cours natif | http://127.0.0.1:8000 | Pendant que MkDocs sert | Les mêmes leçons |
| Portail pédagogique | http://127.0.0.1:8500 | Après le build processus | Valeurs de modèle, provenance et vues pédagogiques |
| Processus Cargo | http://127.0.0.1:8100/state | Après le build processus | JSON avec `ready`, `time_s`, `flowMeasured`, niveaux et commandes |
| PLC Cargo/PMS/Propulsion | https://127.0.0.1:8443 / 8444 / 8445 | Après le démarrage de ces runtimes | Interface d'ingénierie du runtime ; la mise en service du projet reste à faire |
| FUXA | http://127.0.0.1:1881 | Après le démarrage de FUXA | Surface opérateur/éditeur ; les liaisons en direct doivent être configurées |
| Grafana | http://127.0.0.1:3000 | Après le démarrage de Grafana | Des tendances seulement une fois les données historian mises en service |

Un écran FUXA vide/non lié n'est pas le portail pédagogique et ne prouve pas que l'usine a échoué.
Pour un serveur distant, `127.0.0.1` dans le navigateur de ton portable signifie ton portable.
Transfère seulement l'interface dont tu as besoin, par exemple :

```bash
ssh -L 8500:127.0.0.1:8500 your-user@your-server
```

Remplace la destination SSH par le compte de ton vrai serveur ; puis ouvre l'URL locale du portail.
[Référence complète des points d'accès](../08-reference/endpoints-and-interfaces.md)

## Si une étape échoue

| Symptôme | À inspecter | Action suivante |
|---|---|---|
| Un pull écraserait un fichier | `git status --short` | Préserve l'ancien checkout ; utilise la route du checkout séparé ci-dessus |
| Python venv indisponible | Installation Python/venv | Installe le paquet venv de ta distribution |
| Un venv existant pointe vers un Python manquant | `.venv/bin/python` | Préserve/renomme ce venv et recrée-le avec le Python installé |
| Compose v2 indisponible | `docker compose version` | Installe le plugin Compose correspondant à ton installation Docker |
| Impossible de joindre le daemon | `docker info` | Vérifie l'état du daemon et l'accès de l'utilisateur avant les commandes du lab |
| Le port est occupé | `ss -ltn` et `docker compose ps` | Identifie le service existant ; ne tue pas de processus sans rapport |
| FMU manquante ou build échoué | Sortie du builder ; `docker compose logs --tail=80 cargo-plant` | Résous la première erreur build/runtime ; smoke doit passer avant les démos |
| Commande pompe Cargo active, débit nul | Bus PMS et `powerAvailable` | Établis l'alimentation comme montré dans le premier exercice ; puis vérifie les retours/pannes |
| Historian périmé après arrêt d'un PLC | Qualité/horodatages OPC UA | Suis la procédure d'interruption/reprise mise en service |
| Erreur de dérive de source | Commit enregistré de l'exécution | Reprends avec des sources correspondantes ou démarre une nouvelle exécution ; ne réécris jamais la provenance |

Arrête un lab d'apprentissage temporaire avec `docker compose stop` ; cela conserve conteneurs et volumes.
Ne supprime pas les volumes pour corriger une erreur inexpliquée. Pour un déploiement géré par systemd,
utilise le [guide du daemon](server-daemon-deployment.md) afin que le gestionnaire ne le redémarre pas de manière inattendue.

Lorsque tu signales un échouement, incluis la commande en échec, son erreur, `git rev-parse HEAD`,
`docker compose version` et les journaux de services pertinents. Masque les identifiants et les adresses privées.

Ton prochain jalon est une observation Cargo expliquée. L'acceptation complète exige plus tard
une mise en service PLC/OPC UA/HMI/historian en direct, 21 exécutions d'expériences vérifiées, des preuves de redémarrage et de restauration.
