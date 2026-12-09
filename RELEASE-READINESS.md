# Préparation de la publication

Ce dépôt est un **candidat à la mise en service sur le serveur cible**.

**Correction de l'expérience apprenant :** les contrôles sur les sources n'établissent pas que le cours
est complet ou facile à suivre. Le Learning Portal exécutable s'ouvre désormais sur un
démarrage guidé en sept étapes (Guided start) au lieu du tableau de bord de référence, et les valeurs
en direct manquantes restent visiblement inconnues. Le [backlog d'expérience apprenant](docs/00-learning/learner-experience-backlog.md)
suit toujours les visites d'écrans mises en service, les révisions complètes de chapitres et
les tests indépendants d'apprenants. Il s'agit d'un parcours de première session testé, pas de l'affirmation
que le cours complet est terminé.

L'[audit de mise à niveau evidence-first](docs/09-research/upgrade-audit-2026-09-05.md)
consigne le parcours d'apprentissage, les réparations de vérification, la compatibilité des preuves et
la fourniture autonome du cours. Un healthcheck d'un conteneur de cours n'est pas une acceptance OT.

## Ce qui a été validé dans l'environnement de build actuel

- imports et syntaxe des sources Python/test
- analyse YAML de Docker Compose et du fichier override de production
- analyse YAML des workflows GitHub Actions
- analyse YAML de la navigation MkDocs
- traçabilité du mapping processus ↔ I/O ↔ PLC
- résolution du contrat alarm-to-domain
- cohérence de la documentation I/O générée
- contrats d'expériences de recherche
- contrat pédagogique des chapitres 01–10
- manifeste des sources visuelles réelles des chapitres 01–10
- liens Markdown locaux / structure de la documentation
- politique d'épinglage des dépendances / aucune image d'exécution `latest`
- syntaxe shell des scripts de déploiement
- contrats d'atteinte des défauts déterministes et d'accessibilité des alarmes
- contrats de séparation des chemins contrôle vs supervision
- contrat normalisé de timestamp/provenance de l'observateur d'exécution
- utilitaires de preuves expected-conduit, process-residual et historian-freshness
- contrat de coupure/restauration du réseau opérationnel OPC UA réservé à la supervision
- périmètre de projet lisible par machine, couverture du navire et limites d'architecture
- contrats data-semantics, timebase, image-provenance et detection-claim
- agrégation des répétitions qui conserve les métriques indisponibles
- outillage du dossier d'acceptation Gates A–G indexé par checksum
- orchestration de mise en service reprenable avec épinglage de commits, sorties limitées à l'exécution et preuves manuelles hachées
- structure, navigation, repli hors ligne et sémantique des données indisponibles de la première session guidée

## Ce qui n'est pas encore affirmé volontairement

Cet environnement de build n'a pas de démon Docker et ne peut pas exécuter la pile Compose intégrée. Par conséquent, ce document **n'affirme pas** :

- tous les conteneurs ont démarré avec succès ensemble,
- les FMU ont été compilées sur l'image cible,
- trois projets OpenPLC ont été déployés,
- des NodeId OPC UA en direct ont été découverts,
- des valeurs du historian ont été ingérées,
- FUXA a été lié à des tags en direct,
- la persistance au redémarrage du serveur cible a été prouvée,
- les sept expériences ont produit des preuves d'exécution,
- une restauration de sauvegarde a été démontrée sur un hôte propre.

Ces affirmations ne deviennent valides qu'une fois les Gates A–G de `docs/04-build/server-acceptance-test.md` passées sur le serveur cible.

## Première séquence sur le serveur cible

```bash
./labctl setup
./labctl commission start
```

Conservez le répertoire d'exécution imprimé et utilisez `./labctl commission resume <run-dir>`. L'orchestrateur complète les gates automatisables et imprime les libellés de preuves exacts requis pour les points de contrôle OpenPLC, HMI, redémarrage et restauration. Il refuse la dérive des sources, les exécutions sales, les index d'expériences non vérifiés et les incohérences de hachage des preuves.

Une fois le runtime de contrôle/supervision en bon état, et **avant le test de redémarrage de la Gate G** :

```bash
./labctl runtime-verify
sudo ./deploy/install-systemd.sh
```

Exécutez enfin toutes les expériences, conservez leurs preuves requises, testez le redémarrage du daemon et effectuez un test de restauration.

L'[audit lecteur d'abord](docs/09-research/reader-first-audit-2026-09-07.md)
consigne les défauts des sources, les correctifs, la couverture et le travail restant sur l'exécution et l'apprentissage.
GitHub est la cible de publication ; un site web séparé est optionnel, ce n'est pas une gate de publication.

La Gate F agrège des répétitions comparables issues du même commit propre. Terminez par `./labctl commission finalize <run-dir>`. Ni l'orchestrateur ni le constructeur de dossier ne convertissent une preuve manquante en réussite.

Ce n'est que lorsque l'environnement d'exécution canonique est sain que la tranche verticale optionnelle de fidélité réseau doit être tentée ; ses preuves NF-A–NF-G sont séparées des Gates A–G de base.

## Règle de publication

Ne modifiez pas ce document en « testé intégralement » sur la seule base de captures d'écran ou du démarrage des services. L'acceptation de la publication exige des preuves traçables processus/protocole/contrôleur/opérateur.

Le dépôt peut être publié en tant que **candidat à la mise en service sur le serveur cible** après le passage de sa gate CI statique. Il ne doit pas être annoncé comme une plateforme entièrement mise en service ou validée expérimentalement tant que le dossier conservé n'a pas passé.
