# Mise en service de la HMI opérateur FUXA

FUXA est la surface HMI/SCADA opérateur de ce projet.

Projet officiel :
https://github.com/frangoteam/FUXA

## Pourquoi FUXA

Son projet open source actuel prend en charge la connectivité industrielle incluant OPC UA et Modbus, un éditeur visuel basé sur SVG, des alarmes et un historique d'alarmes.

Le dépôt fixe FUXA à `1.3.4`. L'historique de sécurité 2026 de FUXA fait partie de la leçon : une HMI est elle-même un logiciel qui doit être patché, authentifié et placé dans la bonne zone réseau.

## 1 — Démarrer la HMI

```bash
docker compose up -d fuxa
```

Ouvre :

```text
http://127.0.0.1:1881
```

## 2 — Mettre en service l'OPC UA d'OpenPLC en premier

Ne construis pas l'écran à partir de balises devinées.

Pour chaque domaine :

1. déploie le projet PLC,
2. active OPC UA,
3. parcours le serveur,
4. vérifie les NodeIds exacts,
5. enregistre la politique/mode de sécurité et l'authentification,
6. crée seulement ensuite la connexion de périphérique FUXA.

## 3 — Créer le périphérique Cargo

Vise le point de terminaison OpenPLC Cargo accessible depuis le conteneur FUXA.

Utilise le profil de sécurité que tu as mis en service dans OpenPLC plutôt que de laisser anonymous/no-security comme exercice final.

## 4 — Construire l'affichage de la tâche

Utilise/importe :

```text
fuxa/widgets/cargo-operator-display.svg
```

Lie :

```text
Source level
Destination level
Flow
Pressure
Valve command/position/feedback
Pump command/feedback
Transfer permit
Safety trip
```

## 5 — Alarmes

Crée des alarmes à partir des balises du PLC pertinentes pour l'opérateur.

Utilise `alarms/catalog.json` comme source de rationalisation, pas comme base de données FUXA finale elle-même.

Pour chaque enregistrement d'alarme :

- la priorité,
- le déclencheur,
- la conséquence,
- la réaction de l'opérateur,
- le délai attendu.

Le moteur d'alarmes de FUXA gère l'état actif, l'acquittement et l'historique des alarmes définies par le projet.

## 6 — Répéter pour Power et la Propulsion

Importe/référence :

```text
fuxa/widgets/pms-operator-display.svg
fuxa/widgets/propulsion-operator-display.svg
```

Le premier écran doit répondre à une question opérationnelle. Les détails de protocole bruts appartiennent aux pages d'ingénierie/diagnostic.

## 7 — Exercice de sécurité

Une fois le fonctionnement normal établi :

- active l'authentification FUXA,
- limite la HMI au réseau opérateur,
- garde les ports de gestion OpenPLC sur la voie d'ingénierie,
- compare les privilèges des écritures HMI et du déploiement d'Editor,
- capture l'établissement de session OPC UA et le trafic applicatif.

La leçon est la **séparation des rôles** : le contrôle opérateur n'est pas l'ingénierie ou le déploiement de programme.


## Amorçage du projet

Le dépôt inclut :

```text
fuxa/project-skeleton.json
```

L'API actuelle de FUXA documente :

```text
GET  /api/project
POST /api/project
```

pour la récupération et le remplacement complets du projet.

N'utilise pas l'API pour injecter des NodeIds OPC UA devinés. Mets d'abord en service les nœuds OpenPLC, puis crée ou importe le projet opérateur et enregistre ou exporte-le dans le contrôle de version.
