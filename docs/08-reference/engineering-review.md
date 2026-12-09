# Revue d'ingénierie

Cette page consigne l'audit technique actuel du dépôt.

## Ce qui est exécutable

- les équations de transfert Cargo dynamiques en Modelica,
- le modèle Power Management dynamique à deux générateurs,
- le modèle dynamique propulsion/machine,
- la chaîne de construction FMU Co-Simulation pour les trois domaines,
- un runtime de processus générique utilisant FMPy,
- trois services logiciels I/O Modbus TCP,
- le Structured Text IEC 61131-3 pour Cargo, PMS et Propulsion,
- trois conteneurs OpenPLC Runtime,
- le couplage inter-systèmes du Vessel Coordinator des dépendances électriques,
- la chronique d'alarmes pédagogique rationalisée,
- le runtime HMI opérateur FUXA,
- les outils de découverte OPC UA en direct,
- l'architecture historian OPC UA,
- InfluxDB / Grafana,
- les sidecars de capture de paquets par namespace,
- l'analyse hors-ligne Zeek,
- un scénario de mise en service intégré à trois domaines avec chronologie de preuves structurée,
- le Learning Portal guidé.

## Ce qui requiert une mise en service par l'utilisateur

### Projet OpenPLC Editor
Le dépôt fournit le Structured Text et la carte I/O prévue. L'architecture OpenPLC Runtime actuelle attend que le projet Editor génère/déploie la configuration des plugins Remote-I/O et OPC-UA.

Par conséquent, l'apprenant doit toujours :
1. créer/importer le projet dans OpenPLC Editor,
2. configurer le périphérique Modbus Remote I/O,
3. mapper les groupes I/O,
4. activer/configurer OPC UA,
5. déployer vers le Runtime.

C'est documenté plutôt que caché.

### OPC UA NodeIds
La configuration Telegraf contient des noms d'exemple. L'apprenant doit parcourir le serveur OpenPLC OPC UA déployé et vérifier les namespace/NodeIds réels avant de considérer l'ingestion par le historian comme mise en service.

Le dépôt inclut désormais `./labctl opcua <domain>` qui parcourt le serveur **en direct** et enregistre les preuves NodeId/namespace/type/status/timestamp sous `evidence/opcua/`.

## Process-model boundary

Le modèle de processus Cargo est un modèle de transfert dynamique simplifié.

Il convient à l'enseignement de :
- les changements d'état causaux,
- le séquencement pompe/vanne,
- l'évolution du niveau des cuves,
- les concepts de pression/charge hydraulique,
- les relations contrôle/feedback.

Il ne prétend pas à :
- la fidélité thermodynamique cryogénique,
- la mécanique de confinement à membrane,
- les vraies courbes de pompe LNG,
- la dynamique BOG/reliquéfaction,
- les calculs de sécurité approuvés par la classification.

Celles-ci relèvent de la couche de référence/recherche marine sauf si un modèle validé dédié est ajouté.

## Frontière de navigation

Sans matériel GNSS, NMEA 0183 est enseigné par rejeu de données enregistrées à l'aide des outils GPSD.

Le rejeu est utile pour :
- l'analyse des phrases,
- le comportement transport/client,
- l'analyse des preuves.

Le rejeu n'est pas présenté comme un capteur en direct.

## Frontière des modèles PMS et propulsion

PMS et propulsion ont désormais des modèles Modelica dynamiques dédiés et des programmes de contrôle IEC 61131-3. Leurs sorties sont calculées à partir d'équations documentées et d'entrées de commande/défaut explicites ; ce ne sont pas de simples nombres de tableau de bord.

Ce sont des **modèles pédagogiques**, pas des jumeaux numériques de constructeur.

Le modèle PMS ne prétend pas détailler les transitoires électromagnétiques des générateurs, les études de protection/AVR ni les algorithmes propriétaires de gestion de charge marine.

Le modèle de propulsion ne prétend pas être un modèle de moteur WinGD/MAN/Wärtsilä, ni reproduire la fidélité combustion/turbocompresseur, l'analyse torsionnelle, ni un modèle de coque/hélice validé.

Voir `model-assumptions.md` pour le contrat de modélisation actuel.

## Runtime validation still required

Le dépôt passe les vérifications statiques dans cet environnement de build, mais cet environnement ne fournit pas de daemon Docker. Un contributeur doit réaliser la mise en service runtime de bout en bout documentée sur un hôte capable de Docker et conserver les preuves.

## Règle de revue récursive

Avant d'étendre le lab :

```text
process equation
↔ I/O map
↔ PLC tag
↔ protocol message
↔ historian point
↔ visual
↔ walkthrough
↔ source/reference
```

Un changement est incomplet si l'une de ces couches dérive des autres.
