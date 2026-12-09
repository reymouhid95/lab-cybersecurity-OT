# Sélection des technologies et politique de versions

Le projet ne choisit pas une technologie parce qu'elle est la plus récente. Il choisit la meilleure adéquation pour un rôle d'ingénierie précis.

## Runtime et orchestration

**Docker Compose v2 + systemd** — déploiement de référence sur serveur unique. Il garde les identités réseau et la capture de paquets au niveau du namespace simples et reproductibles.

**k3s/Kubernetes** — extension de recherche optionnelle. Kubernetes 1.37 a été publié le 26 août 2026 ; k3s est une distribution légère conforme. Il n'est volontairement pas le défaut parce que la couche CNI n'est pas nécessaire pour les objectifs d'apprentissage OT centraux de ce lab.

## Simulation de processus

**OpenModelica 1.27.0** — version stable officielle actuelle et chaîne d'outils Modelica/FMI open-source appropriée.

## Runtime de contrôleur

**OpenPLC Runtime 4.1.9 + OpenPLC Editor 4.2.10** — choisi parce que le projet a besoin d'un runtime PLC éducatif IEC 61131-3 avec intégration Modbus et OPC UA.

## HMI opérateur

**FUXA 1.3.4** — version actuelle du projet sélectionnée pour l'enseignement SCADA/HMI open-source. Elle doit rester restreinte à la boucle de rétroaction/proxy inverse sur un serveur partagé et n'est pas exposée directement à Internet.

## Historian

**Telegraf 1.39.3 + InfluxDB 2.9.1 + Grafana 13.2** — des épinglages explicites évitent la dérive silencieuse de version majeure. InfluxDB 2.9.1 est le patch 2.x revu utilisé ici ; 2.9 active par défaut le hachage des tokens API, donc un déploiement persistant existant doit conserver tout token client en clair dont il a encore besoin et passer la validation sauvegarde/restauration avant que la mise à jour ne soit acceptée. La documentation Docker d'InfluxDB avertit que le tag `latest` passera à InfluxDB 3 Core en septembre 2026, donc le projet n'utilise jamais `influxdb:latest`.

## Preuves réseau

**Zeek 8.0.10 LTS** — sélectionné plutôt que la branche de fonctionnalités plus récente parce que les outils de preuve bénéficient de la stabilité LTS. Zeek 8.2 est disponible, tandis que 9.0 est encore en release candidate au moment de cette revue.

**Suricata 8** — extension de signatures/IDS optionnelle. Zeek reste l'analyseur principal de protocole/preuve parce que les exercices centraux mettent l'accent sur les preuves de connexion et de transactions Modbus plutôt que sur des alertes de signatures uniquement.

## Extension de fidélité réseau

**Containerlab 0.77.0** — sélectionné uniquement comme extension optionnelle de plan de données explicite. Son type `ext-container` peut attacher des liens aux conteneurs détenus par Compose sans reprendre leur cycle de vie, et 0.77 ajoute la réconciliation `apply`. Ce n'est pas le daemon canonique parce que la restauration au redémarrage des interfaces doit d'abord être prouvée sur le serveur cible.

**Routage statique Linux + nftables** — application routée/refus par défaut en premier choix. L'objectif est une politique de conduit auditable, pas l'imitation d'un produit de pare-feu industriel spécifique.

**Open vSwitch** — candidat uniquement quand un point d'observation SPAN/miroir passif est requis par une expérience. La capture par namespace/interface reste plus simple pour le lab de référence.

**GNS3 / EVE-NG** — environnements de comparaison optionnels centrés sur l'appliance, pas des dépendances de référence. GNS3 ne présente pas explicitement son support Docker comme une gestion réelle d'infrastructure conteneurs, tandis qu'EVE-NG exige que les utilisateurs fournissent leurs propres images constructeur.

**FRRouting** — non sélectionné pour la Phase 3A. Le routage statique Linux suffit tant que le comportement de routage dynamique n'est pas lui-même un objectif de recherche ou d'enseignement.

La décision détaillée et les gates d'acceptation runtime se trouvent dans `docs/03-architecture/network-fidelity-decision.md` et `network/fidelity-contract.json`.

## Sélection des protocoles

Les protocoles sont choisis par rôle système, pas par récence :

- **Modbus TCP** — enseignement simple du I/O de processus de style héritage et inspection des paquets.
- **OPC UA** — intégration moderne structurée de supervision/historian avec découverte, modélisation d'information et mécanismes de sécurité.
- **NMEA 0183** — rejeu de données enregistrées pour l'apprentissage de la navigation série héritage.
- **NMEA 2000/CAN** — extension d'architecture/CAN à portée limitée ; aucune base de données PGN sous licence n'est redistribuée.
- **IEC 61162-450/460** — référence actuelle de sécurité/sûreté Ethernet marine. IEC 61162-460:2024 est un add-on à 61162-450 pour des exigences de sécurité/sûreté plus élevées ; le lab ne revendique pas la conformité.

Un protocole plus récent n'est pas automatiquement mieux adapté.
