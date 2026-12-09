# Inventaire des composants et niveau de validation

Cette page répond à une question simple : **qu'est-ce qui existe dans le projet, quel rôle joue-t-il, et qu'est-ce qui a réellement été validé ?**

Les frontières lisibles par machine sont maintenues dans `config/project-scope.json`, `config/architecture-contract.json`, `vessel/coverage-contract.json`, et `config/data-semantics-contract.json`.

Étiquettes de validation :

- **Static PASS** — la source/la configuration/le contrat est couverte par des gates locales automatisées.
- **Target runtime required** — doit être exercé sur le serveur capable de Docker avant que les preuves de publication ne soient complètes.
- **Reference only** — enseigné à partir de sources maritimes/normatives réelles ; pas revendiqué comme une implémentation conforme exécutable.

## Cœur cyber-physique

| Composant | Rôle | Représentation | Validation actuelle | Acceptation sur le serveur cible |
|---|---|---|---|---|
| Processus Cargo | profil pédagogique de déchargement de navire | simulation dynamique Modelica/FMI | Static PASS | exécuter les expériences de base causale + blocage + biais |
| Processus PMS | installation pédagogique à deux générateurs | simulation dynamique Modelica/FMI | Static PASS | exécuter les tests de pas de charge, de trip, de réserve/délestage |
| Processus Propulsion | installation pédagogique moteur/arbre/auxiliaires | simulation dynamique Modelica/FMI | Static PASS | exécuter les tests de pré-lubrification, de démarrage et de défaut de refroidissement |
| Vessel Coordinator | couplage électrique/opérationnel inter-domaines | vrai service logiciel | Static PASS | vérifier l'ordonnancement des événements couplés |
| Cargo/PMS/Propulsion I/O | abstraction d'I/O distant face au protocole | émulation Modbus TCP | Static PASS | capturer les paquets et les comparer avec la carte des tags |
| Cargo/PMS/Propulsion PLC | logique de contrôle | IEC 61131-3 Structured Text sur OpenPLC Runtime | source/mapping PASS | déployer les trois projets Editor et vérifier l'état en ligne |

Le Vessel Coordinator échange les valeurs de dépendance à travers les trois API HTTP de processus. Il est volontairement séparé du chemin de contrôle OpenPLC ↔ Modbus Remote I/O ; ses événements ne doivent pas être décrits comme du trafic Modbus sauf si une capture montre réellement une action Modbus distincte.

## Opérations et preuves

| Composant | Rôle | Représentation | Validation actuelle | Acceptation sur le serveur cible |
|---|---|---|---|---|
| OPC UA | interface de supervision structurée | vrai service OpenPLC OPC UA | discovery/binding tooling PASS | découvrir les NodeIds live exacts ; rejeter les liaisons manquantes/ambiguës |
| Telegraf | ingestion OPC UA | vrai logiciel | config contract PASS | ingérer uniquement les nœuds live vérifiés |
| InfluxDB | magasin historian | vrai logiciel | explicit dependency pin | vérifier les échantillons frais et les lacunes de panne |
| Grafana | visualisation historique | vrai logiciel | explicit dependency pin | comparer les graphiques avec les valeurs PLC/processus |
| FUXA | surface opérateur/HMI | vrai logiciel | project lifecycle tooling PASS | lier les tags live ; valider/exporter le projet mis en service |
| Alarm Chronicle | chronologie pédagogique des événements/alarms | vrai service logiciel pédagogique | logic tests PASS | comparer la chronologie avec les preuves processus/PLC |
| Learning Portal | surface d'explication-réponse et de provenance des données | vrai logiciel | static/read-only contract PASS | vérifier l'état live sans autorité de contrôle |
| Capture par namespace | preuves PCAP | sidecars tcpdump partageant le namespace cible | architecture tests PASS | capturer le trafic Modbus/OPC UA |
| Zeek | analyse hors-ligne protocole/connexion | vrai outil de preuve | explicit LTS pin + classifier tests | générer des journaux à partir des PCAP capturés |
| Vérificateur de fraîcheur du historian | preuves de perte de données de supervision | vrai outil d'analyse | tests PASS | prouver séparément la panne OPC UA/historian et la perte de la source processus |
| Analyseur de résidus de processus | preuves d'intégrité cyber-physique | vrai outil d'analyse | tests PASS | comparer le débit Cargo mesuré et le débit inféré |
| Classifieur de conduits | preuve de source réseau attendue/inattendue | vrai outil d'analyse | tests PASS | classifier les flux Zeek par rapport à la vérité terrain de conduit fixe |
| Orchestrateur de mise en service | exécution reprenable des Gates A–G et intégrité des preuves | vraie machine à états côté hôte | unit/static PASS | exécuter sur le commit cible propre ; finaliser le dossier haché |

## Navigation et couche de référence maritime

| Composant | Rôle | Statut |
|---|---|---|
| NMEA 0183 | enseignement de la navigation série héritage | rejeu de données enregistrées sans matériel GNSS ; vrais concepts de protocole |
| NMEA 2000 | enseignement du réseau marine basé sur CAN | extension de référence/optionnelle ; base de données PGN sous licence non redistribuée |
| CAN/J1939 | concepts de réseau machine | extension pédagogique logicielle/CAN à portée limitée, usage spécifique à l'équipement explicitement indiqué |
| IEC 61162-450/-460 | Ethernet de navigation marine | couche normative/référence uniquement ; aucune revendication de conformité |
| Ship/shore ESD | contexte de sécurité du transfert de gaz-carrier | référence appuyée par SIGTTO + permissive pédagogique ; pas un SSL certifié |
| K-Chief/K-Safe/K-Gauge, ABB PEMS, Wärtsilä gas/engine systems | ancrages d'architecture de navire réel | référence officielle constructeur/industrie ; non clonée ni équivalente constructeur |

## Déploiement

Le déploiement de référence toujours actif est **Docker Compose v2 + systemd sur un serveur Linux unique**. k3s/Kubernetes est volontairement une extension de recherche optionnelle parce que le laboratoire par défaut dépend d'identités OT stables et d'une attribution de paquets par namespace facile.

Tous les ports d'application exposés dans le fichier Compose de référence se lient à `127.0.0.1`. L'accès distant doit être fourni via un chemin d'administration sécurisé explicitement conçu plutôt que d'ouvrir le laboratoire directement à Internet.

## Ce que « complet » signifie

Le dépôt peut être dit **source-complete** lorsque toutes les gates statiques/recherche/pédagogie/traçabilité passent. Il ne peut être dit **runtime-commissioned** qu'après que le serveur cible a terminé les Gates A–G dans `docs/04-build/server-acceptance-test.md` et conserve les preuves.
