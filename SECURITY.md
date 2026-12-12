# Sécurité du laboratoire

## Objet

Ce laboratoire est conçu uniquement pour un enseignement contrôlé.

## Restrictions obligatoires

- Ne pas utiliser le lab pour attaquer des systèmes réels.
- Ne pas exposer le lab sur Internet.
- Ne pas utiliser les scripts en production.

## Configuration initiale

- Modbus TCP est sans authentification.
- OPC UA est sans authentification au démarrage.
- `OPCUA_ENABLE_AUTH=true` exige `OPCUA_USERNAME` et `OPCUA_PASSWORD` : sans eux, le serveur **refuse de démarrer**. Avec eux, l'offre d'identité est réduite au jeton nommé (`set_identity_tokens([ua.UserNameIdentityToken])`) : les clients anonymes sont refusés à l'endpoint. Laissez `false` pour le TP, comportement par défaut.
  - Limite assumée : sans TLS, le mot de passe traverse le réseau en clair — acceptable uniquement sur un lab local non exposé (voir *Restrictions obligatoires*).
- MQTT est clair sur le port 1883.
- MQTT ne possède aucun compte au démarrage.
- TLS sur le port 8883 reste optionnel.
- Flask expose une API locale sans authentification.
- Les ports hôtes sont limités à `127.0.0.1`.
- L’interface HMI est publiée uniquement sur `127.0.0.1:8090` et lit les volumes de journaux en lecture seule ; son propre journal est temporaire dans le conteneur.
- La commande de pompe HMI est volontairement sans authentification pour le TP et ne contrôle que le simulateur local.
- Les journaux Docker restent consultables avec `docker compose logs` ; le tableau HMI lit une copie de logs applicatifs et les journaux Zeek.

## Exceptions de durcissement

- `mqtt` ne peut pas utiliser `cap_drop: ALL` : l'entrypoint `eclipse-mosquitto` remet les droits de ses volumes nommés au démarrage et **boucle en crash** sans `CAP_CHOWN`/`CAP_SETGID` (constaté le 2026-12-12). Ce service garde `no-new-privileges`, un healthcheck et une limite mémoire ; l'exception est codée dans `tools/security_gate.py` (`CAP_DROP_EXEMPT`).
- Les 26 services du profil `vessel` ont reçu `no-new-privileges` et une limite mémoire (2026-12-12), mais pas `cap_drop: ALL` : cette pile n'a pas été validée en exécution ici, et le cas `mqtt` montre le risque de l'appliquer à l'aveugle.
- Healthchecks validés sur le lab M2, `influxdb` et `grafana`. Sans healthcheck : `fuxa`, `openplc-cargo/pms/propulsion` (images non téléchargées dans ce checkout), `telegraf` (aucun endpoint HTTP) et les outils one-shot (`modelica-builder`, `capture-*`, `zeek-offline`, `commissioning-*`). Liste tenue à jour dans `tools/security_gate.py` (`HEALTHCHECK_REQUIRED`).

## Accès et rôles (optionnel)

Par défaut le lab reste **ouvert** : les exercices d'attaque de `scenario/attack-scenarios.md` en dépendent. Deux variables protègent les surfaces d'écriture sans toucher à la lecture :

| Variable | Rôle | Effet quand elle est renseignée |
|---|---|---|
| `API_TOKEN` | opérateur (API OpenPLC) | tout `POST /api/control/*` exige `Authorization: Bearer <token>` ; les `GET` restent ouverts (viewer) |
| `HMI_PASSWORD` (+ `HMI_USER`) | opérateur (HMI) | la HMI exige une Basic Auth ; `/health` reste ouvert pour le healthcheck ; la HMI transmet `API_TOKEN` aux commandes |
| `SECURE_MODE` (+ `MQTT_USER`, `MQTT_PASSWORD`) | opérateur (broker MQTT) | `allow_anonymous false` et fichier de mots de passe généré au démarrage à partir de `MQTT_USER`/`MQTT_PASSWORD` ; le healthcheck s'authentifie alors automatiquement |

Règles :

- variable vide ou absente = surface ouverte, comportement du TP ;
- `SECURE_MODE=true` **sans** `MQTT_PASSWORD` arrête le conteneur MQTT (échec fermé) plutôt que de repartir en anonyme ;
- la HMI ne transmet le jeton que sur les commandes, jamais sur les lectures ;
- ne placez aucun secret de production dans ces variables : le lab est local et non exposé (voir *Restrictions obligatoires*).

Renseigner ces variables change le contrat des exercices : « commander la pompe sans authentification » renvoie alors `401`. C'est le but — documentez le résultat dans le compte rendu.

## Points de sécurité

- Ne pas relier le lab à une usine réelle.
- Ne pas saisir de secret dans `.env`.
- Ne pas utiliser de mot de passe réel.
- Ne pas importer de certificat de production.
- Ne pas laisser Docker Desktop exposé sur toutes les interfaces.
- Ne pas lancer d’attaque depuis ce lab vers Internet.
- Ne pas considérer une alerte Zeek comme une preuve définitive.
- Ne pas utiliser les scripts comme mécanismes de défense en production.
- Ne pas confondre le simulateur Python avec un contrôleur industriel qualifié.
- Ne pas copier des données opérationnelles dans les exercices.
- Toute utilisation doit être autorisée, locale et documentée.

## Vulnérabilités étudiées

- absence d’intégrité Modbus ;
- absence d’authentification Modbus ;
- absence de chiffrement MQTT ;
- absence d’authentification MQTT ;
- absence d’authentification OPC UA ;
- confiance accordée aux valeurs ;
- faux positifs possibles dans Zeek ;
- absence de détection OPC UA native.

## Matrice des surfaces

| Surface | Accès | Par défaut (TP) | Contrôle optionnel | Exercice concerné |
|---|---|---|---|---|
| Modbus TCP | `127.0.0.1:502` (+ `5020`-`5022` en profil `vessel`) | aucune authentification, écriture libre | aucune, volontairement | falsification d'un registre |
| MQTT | `127.0.0.1:1883` | `allow_anonymous true` | `SECURE_MODE=true` + `MQTT_PASSWORD` (+ `MQTT_USER`) | publication d'un faux message |
| OPC UA | `127.0.0.1:4840` | clients anonymes acceptés | `OPCUA_ENABLE_AUTH=true` + `OPCUA_USERNAME` / `OPCUA_PASSWORD` | lecture sans compte |
| API OpenPLC | `127.0.0.1:8080` | commandes ouvertes (viewer : lectures) | `API_TOKEN` : Bearer exigé sur les `POST` | commande de pompe sans auth |
| HMI | `127.0.0.1:8090` | page ouverte | `HMI_PASSWORD` (+ `HMI_USER`) : Basic Auth, `/health` exempté | — |
| Journaux Zeek / HMI | volume `zeek-logs` monté en lecture seule dans la HMI | lecture locale | — | analyse des preuves |
| Grafana / InfluxDB / FUXA | `3000` / `8086` / `1881` (profil `vessel`) | jetons générés dans `.env`, échec fermé si absents | — | — |
| Conteneurs | — | `no-new-privileges` partout, `cap_drop: ALL` sauf `mqtt`, aucun `privileged`, aucune Socket Docker, ports en `127.0.0.1` | — | — |
| Fichier `.env` | disque hôte | mode `0600`, ignoré par git, validé par `./labctl secrets-check` | — | — |
| Dépôt et CI | GitHub | aucun jeton dans le workflow, actions épinglées par SHA, `permissions: contents read` | — | — |

**Lecture** : la colonne *Par défaut* décrit ce que le TP exige ; la colonne *Contrôle optionnel* décrit ce qui s'active en renseignant une variable dans `.env`. Tant que `.env` garde ces variables vides, aucun contrôle n'est actif et les exercices d'attaque restent valables.

**Rôles** : `viewer` = lectures (`GET`, page HMI sans mot de passe) ; `opérateur` = commandes (`POST /api/control/*`, `HMI_PASSWORD`, comptes MQTT et OPC UA). Il n'existe pas de rôle d'administration : le lab n'a rien à administrer.

## Architecture sûre

Avant un déploiement OT réel : segmenter les réseaux, restreindre les flux, authentifier les clients, utiliser TLS, signer les configurations, conserver les journaux, sauvegarder les données et définir une réponse aux incidents.
