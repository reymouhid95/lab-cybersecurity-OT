# Changelog

Toutes les modifications notables de ce projet sont documentées dans ce fichier.

Le format est basé sur [Keep a Changelog](https://keepachangelog.com/fr/1.1.0/).
Ce projet utilise [Semantic Versioning](https://semver.org/lang/fr/).

## [Unreleased] — 2026-12-09 — reprise et mise en cohérence

### Added

- Contrat du lab M2 dans `tests/test_m2_lab_contract.py` : cinq services sans profil, pile navire derrière le profil `vessel`, réseau `usine-net`, adresses fixes, ports en boucle locale, `cap_drop`, healthchecks, politique de redémarrage et rotation des journaux.
- Tests de non-régression des callbacks MQTT (`tests/test_openplc_mqtt_callbacks.py`), dont un test qui rejoue le dispatch réel de paho-mqtt 2.x.
- Section « État du projet » dans `README.md` : état de départ, actions menées, résultats mesurés et sujets ouverts.
- Section « Which stack runs today? » dans `docs/04-build/first-run.md` et avertissement en tête de `docs/start-here.md`.
- Dépôt courant `reymouhid95/lab-cybersecurity-OT` ; la source historique `Lemar00/lab-cybersecurity-OT` reste configurée en local sous le nom `lemar00-upstream`.
- Contrôle d'accès optionnel : `API_TOKEN` protège les commandes de l'API OpenPLC (rôle opérateur, lectures ouvertes) et `HMI_PASSWORD`/`HMI_USER` protègent la HMI en Basic Auth (`/health` reste ouvert) ; les variables vides gardent le lab ouvert comme le veulent les exercices. Six tests dans `tests/test_secure_mode.py`.
- `tools/security_gate.py`, septième gate branché à `labctl test`, `labctl review` et à la CI : ports en boucle locale, absence de `privileged` et de `docker.sock`, durcissement du lab M2, capture Zeek via le namespace OpenPLC, surfaces ouvertes déclarées dans `SECURITY.md`, échec fermé du drapeau OPC UA, hygiène des secrets et workflow CI en lecture seule.
- Authentification OPC UA réelle en option : `OPCUA_ENABLE_AUTH=true` exige `OPCUA_USERNAME`/`OPCUA_PASSWORD` (sinon le serveur refuse de démarrer) et l'endpoint n'offre plus que le jeton nommé, ce qui refuse les clients anonymes. Six tests dans `tests/test_opcua_auth_flag.py`.
- Matrice des surfaces dans `SECURITY.md` : chaque surface, son état par défaut, son contrôle optionnel et l'exercice concerné, plus la définition des rôles `viewer` / `opérateur`. `CODEOWNERS` pointe vers le propriétaire réel du dépôt.
- Mode sécurisé MQTT optionnel : `SECURE_MODE=true` sélectionne `mqtt/mosquitto-secure.conf` (`allow_anonymous false`), génère le fichier de mots de passe à partir de `MQTT_USER`/`MQTT_PASSWORD` et **refuse de démarrer** sans mot de passe ; le healthcheck s'authentifie dans ce mode. Quatre tests dans `tests/test_mqtt_secure_mode.py`.

### Changed

- Fusion des deux piles : les 26 services navire sont revenus dans `docker-compose.yml` derrière le profil `vessel` ; `docker-compose.original.yml` est supprimé et les contrats lisent à nouveau le fichier unique, `network/fidelity-contract.json` compris.
- `./scripts/start.sh`, `status.sh`, `test.sh`, `stop.sh` et `capture.sh` créent un `.env` privé au premier lancement : les variables fail-closed de la pile navire exigent une valeur explicite au chargement du fichier Compose, y compris pour démarrer le seul lab M2.
- `./labctl up` démarre les deux piles (`--profile vessel`) et annonce les endpoints M2 puis navire ; `labctl build`, `smoke`, `commission` et `demo` ciblent à nouveau des services présents.
- `README.md`, `START-HERE.md`, `docs/index.md`, `docs/start-here.md` et `docs/04-build/first-run.md` décrivent un fichier Compose unique à deux profils.
- `CONTRIBUTING.md` explicite la politique de langue et l'absence de la branche `cours-m2`.
- `requirements-ci.txt` installe `Flask`, `paho-mqtt` et `pymodbus` pour que la CI exécute les tests du simulateur.

### Fixed

- Callback `on_disconnect` de paho-mqtt 2.x : la lambda à quatre arguments levait un `TypeError` dans le thread réseau, qui mourait silencieusement alors que `/health` continuait de répondre 200 et que les publications `usine/*` s'arrêtaient.
- `.gitignore` : règles `evidence/*`, `historian/generated/*.conf`, état applicatif FUXA, artefacts FMU, `backups/`, `*.db` et `*.sqlite` restaurées.
- `README.md` nomme de nouveau les modèles PMS et propulsion exigés par le contrat de documentation publique.
- `pytest_expected` du `release-manifest.json` aligné sur le nombre réel de tests.

### Removed

- 9 PR Dependabot ouvertes automatiquement à la création du dépôt, et branches Dependabot résiduelles.

## [1.0.0] - 2026-12-06 — version M2

### Added

- Branche pédagogique `cours-m2`.
- Conteneur OpenPLC léger avec simulateur Python.
- Tags `tank_level`, `flow_rate` et `pump_state`.
- Serveur Modbus TCP sur le port 502.
- Serveur OPC UA sur le port 4840.
- Courtier MQTT Mosquitto sur le port 1883.
- Conteneur Zeek pour la capture réseau.
- Réseau unique `usine-net` en `172.20.0.0/24`.
- Scripts de démarrage, arrêt, état, test et capture.
- Cibles Makefile pour le lancement et la maintenance.
- Documentation française pour Master 2 Cybersécurité.
- Exercices ouverts de comparaison des protocoles.
- Exercices de détection d’anomalies dans les logs Zeek.
- Exercice de conception d’une architecture sécurisée.

### Changed

- Recentrage du laboratoire sur les protocoles OT génériques.
- Remplacement des sous-réseaux du navire par un réseau unique.
- Remplacement des services spécifiques au méthanier par quatre conteneurs simples.

### Removed

- Modelica et FMI.
- OpenModelica.
- FUXA.
- Grafana.
- InfluxDB.
- Telegraf.
- Le simulateur 3D.
- Le Learning Portal.
- Le parcours Kubernetes/k3s par défaut.
- Les modèles physiques spécifiques au navire méthanier.

### Fixed

- Configuration initiale prévue pour démarrer en moins de cinq minutes.
- Adresses IP fixes pour faciliter les exercices réseau.
- Documentation séparée entre démarrage, architecture et dépannage.

### Security

- Le lab utilise uniquement des protocoles locaux.
- Les protocoles initialement actifs sont volontairement sans authentification.
- Le lab ne doit pas être exposé sur Internet.
- Le lab ne doit pas être utilisé contre des systèmes réels.
- Aucun secret ou identifiant de production n’est requis.
- Les scripts ne doivent pas être utilisés en production.
