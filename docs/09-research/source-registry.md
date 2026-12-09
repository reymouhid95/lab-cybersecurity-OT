# Registre des sources

Cette page répond à **d'où vient une affirmation**. Elle ne revendique pas que chaque source a été implémentée.

Utilise les libellés de façon cohérente :

- **source de décision** — a changé l'architecture, l'expérimentation ou l'évaluation ;
- **ancre d'ingénierie** — contraint la terminologie ou un concept public d'équipement ;
- **documentation d'implémentation** — explique une interface logicielle ou une version ;
- **contexte seulement** — aide à comparer la portée mais ne fournit aucun résultat implémenté.

Pour la chaîne exacte décision → code → action de l'apprenant → preuve, lis [Ce que la recherche a changé](research-to-model-matrix.md).

## Sources de décisions de recherche

| ID | Source | Ce qui a été adopté | Ce qui n'a pas été importé |
|---|---|---|---|
| `RT-CYBERSHIP-2019` | Tam, Forshaw & Jones, [Cyber-SHIP](https://pearl.plymouth.ac.uk/secam-research/1531/), DOI `10.24868/icmet.oman.2019.005` | portée de système de systèmes et classification explicite du réalisme | matériel de passerelle ou fidélité de jumeau physique |
| `RT-CYBERMAR-2021` | Jacq et al., [Cyber-MAR hybrid range](https://www.cyber-mar.eu/wp-content/uploads/2021/09/Hybrid_cyber_range_use_for_port_risk_assessment.pdf), DOI `10.1109/CSR51186.2021.9527968` | conception de scénario partant de la dépendance | topologie portuaire, couche économétrique ou range physique |
| `RT-MACYSTE-2023` | Longo et al., [MaCySTe](https://crack-mcr.github.io/MaCySTe/), DOI `10.1016/j.softx.2023.101426` | banc d'essai maritime virtuel modulaire et composants de protocole inspectables | portée navigation/RADAR/NMEA ou base de code |
| `RT-LEE-PMS-2024` | Lee, [LNG-carrier PMS HIL test bed](https://www.mdpi.com/2077-1312/12/7/1236), DOI `10.3390/jmse12071236` | fonctions de test PMS nommées et vérification basée sur les scénarios | appareil HIL, paramètres de navire ou revendication de remplacement du FAT |
| `RT-MULLER-2022` | Mueller, Ziras & Heussen, [cyber-physical detection assessment](https://arxiv.org/abs/2202.09352), DOI `10.1109/SmartGridComm52983.2022.9961010` | comparaison réseau seul / processus seul / inter-couches | le jeu de données de l'article, les modèles ML ou le résultat de performance |
| `RT-GHAEINI-2018` | Ghaeini et al., [state-aware anomaly detection](https://tippenhauer.de/publication/ghaeini-18-stateaware/ghaeini-18-stateaware.pdf), DOI `10.1145/3167132.3167305` | attente physique et résidu comme preuves indépendantes | implémentation CUSUM, modèle entraîné ou seuil validé |

## Ancres d'ingénierie maritime

| Source | Utilisée pour | Frontière de revendication |
|---|---|---|
| [Wärtsilä : équipement Cargo typique d'un vraquier LNG de 138,000 m³](https://www.wartsila.com/encyclopedia/term/cargo-handling-equipment-of-a-typical-138-000m3-lng-tanker) | exemple public avec quatre cuves à membrane et deux pompes immergées électriques de 1700 m³/h par cuve | le logiciel agrège huit pompes ; hauteur manométrique, efficacité, densité et géométrie restent des hypothèses pédagogiques |
| [ABB Marine PEMS](https://new.abb.com/marine/systems-and-solutions/digital/control-and-monitoring/PEMS) | rôle de gestion de puissance maritime | aucune configuration ABB ni revendication de conformité |
| [Kongsberg K-Chief 600](https://www.kongsberg.com/globalassets/kongsberg-maritime/km-products/product-documents/k-chief-600-marine-automation-system/) | unités de processus distribuées, E/S à distance, opérateurs centralisés et interfaces mixtes | le dépôt ne clone pas K-Chief |
| [Kongsberg AutoChief 600](https://www.kongsberg.com/globalassets/kongsberg-maritime/km-products/product-documents/366198-f---autochief-600-product-sheet.pdf) | contexte de télécommande de propulsion et de sécurité moteur | aucune logique de commande ni modèle de moteur fournisseur |
| [Wärtsilä UNIC control-system upgrades](https://www.wartsila.com/services-catalogue/engine-services-4-stroke/control-system-upgrades) | concepts démarrage/arrêt, vitesse/charge et sécurité | aucun seuil ni certification fournisseur |
| [Wärtsilä main-engine lubricating-oil system](https://www.wartsila.com/encyclopedia/term/main-engine-lubricating-oil-system) | contexte physique de la condition de permission de pré-lubrification | dynamique pédagogique simplifiée seulement |
| [SIGTTO Cargo Control Room HMI](https://www.sigtto.org/publications/recommendations-for-cargo-control-room-hmi/) | affichage centré sur la tâche et méthode de modèle mental de l'opérateur | aucun texte sous licence reproduit et aucune revendication de conformité |
| [SIGTTO Cargo Alarm Management](https://www.sigtto.org/publications/recommendations-for-management-of-cargo-alarm-systems/) | philosophie des alarmes, rationalisation, noyade d'alarmes et réponse | les valeurs exactes du catalogue sont des choix du projet |
| [SIGTTO ESD Systems](https://www.sigtto.org/publications/esd-systems/) | contexte ESD et ship/shore-link | l'ESD n'est pas implémenté comme système de sécurité approuvé par un classe |

Le profil de navire par défaut utilise une **propulsion principale mécanique** avec des auxiliaires Cargo et machinerie alimentés électriquement. Il ne place pas la puissance de l'arbre principal sur le bus du PMS. Les alternatives de propulsion publiques sont décrites par le concept [dual-fuel électrique](https://www.wartsila.com/encyclopedia/term/df-electric-concept-also-dual-fuel-diesel-eletric-propulsion) de Wärtsilä, le [matériel LNG-carrier hybride électrique](https://www.wartsila.com/marine/products/ship-electrification-solutions/hybrid-electric-lng-carrier) et le [matériel sur le segment des gaziers](https://www.wartsila.com/marine/customer-segments/merchant/small-and-medium-gas-carriers).

## Ancres sécurité et réseau

| Source | Utilisée pour | Frontière de revendication |
|---|---|---|
| [NIST SP 800-82 Rev. 3](https://csrc.nist.gov/pubs/sp/800/82/r3/final) | zones, conduits contrôlés, DMZ et flux autorisés explicites | ne définit pas les sous-réseaux du lab ni ne certifie la conception |
| [IACS UR E26](https://iacs.org.uk/resolutions/unified-requirements/ur-e/ur-e26-new) | contexte du cycle de vie de cyber-résilience maritime | aucune revendication de conformité IACS |
| [IEC 61162-460](https://webstore.iec.ch/) | contexte Ethernet de navigation sûr/redondant | aucun réseau IEC 61162-460 n'est implémenté |
| [NMEA](https://www.nmea.org/) | contexte public d'interface NMEA 0183/2000 | aucun scénario de navigation actuel |
| [ISA101](https://www.isa.org/standards-and-publications/isa-standards/isa-standards-committees/isa101) et [ISA-18](https://www.isa.org/standards-and-publications/isa-standards/isa-18-series-of-standards) | contexte public du cycle de vie HMI/alarmes | philosophie de conception seulement ; les normes sous licence ne sont pas reproduites |
| [EEMUA 191](https://www.eemua.org/Products/Publications/Digital/EEMUA-Publication-191.aspx) | contexte philosophie/base de données/réponse opérateur des alarmes | aucune revendication de conformité EEMUA |

## Documentation d'implémentation logicielle

Les versions sont épinglées dans `DEPENDENCIES.md` ; la documentation ici explique pourquoi chaque interface est utilisée.

| Logiciel | Usage dans le projet | Documentation principale |
|---|---|---|
| OpenPLC Runtime `4.1.9` | runtime de contrôleur IEC 61131-3, Modbus et OPC UA | [dépôt officiel/releases](https://github.com/Autonomy-Logic/openplc-runtime/releases) |
| STruC++ | compilation Structured Text indépendante en CI | [dépôt officiel](https://github.com/Autonomy-Logic/STruCpp) |
| OpenModelica `1.27.0` | modèles physiques et export de co-simulation FMI 2.0 | [Docker](https://openmodelica.org/download/docker/) · [guide FMI](https://openmodelica.org/doc/OpenModelicaUsersGuide/latest/fmitlm.html) |
| FMPy | faire avancer les FMUs exportés | [dépôt officiel](https://github.com/CATIA-Systems/FMPy) |
| PyModbus | E/S logicielles Modbus TCP asynchrones | [dépôt officiel](https://github.com/pymodbus-dev/pymodbus) |
| FUXA `1.3.4` | HMI/SCADA web et import/export de projet | [dépôt officiel](https://github.com/frangoteam/FUXA) · [API projet](https://github.com/frangoteam/FUXA/blob/master/server/docs/openapi.yaml) |
| asyncua | découverte en direct des espaces de noms OPC UA pendant la mise en service | [documentation du paquet](https://pypi.org/project/asyncua/) |
| Zeek `8.0.10` | analyse PCAP et Modbus hors ligne | [analyseur Modbus](https://docs.zeek.org/en/current/scripts/base/protocols/modbus/main.zeek.html) |

## Outillage optionnel de fidélité réseau

La baseline Compose canonique doit rester exécutable sans cette extension.

| Outil | Décision enregistrée |
|---|---|
| [Containerlab `0.77.0`](https://github.com/srl-labs/containerlab/releases/tag/v0.77.0) | sélectionné comme orchestrateur de topologie optionnel ; [`ext-container`](https://containerlab.dev/manual/kinds/ext-container/) peut attacher des liens aux conteneurs gérés par Compose |
| [nftables](https://wiki.nftables.org/wiki-nftables/index.php/Matching_connection_tracking_stateful_metainformation) | candidat sélectionné pour l'application logicielle stateful default-deny ; pas un pare-feu fournisseur |
| [Open vSwitch](https://docs.openvswitch.org/en/stable/faq/configuration/) | miroir passif conditionnel seulement quand une expérimentation l'exige |
| [GNS3 Docker support](https://docs.gns3.com/docs/emulators/docker-support-in-gns3) | examiné, non sélectionné pour l'extension actuelle |
| [EVE-NG](https://www.eve-ng.net/index.php/documentation/howtos/) | examiné, non sélectionné ; les images fournisseur exigeraient un approvisionnement légal séparé |

## Règle du registre

Ajouter une URL ici ne suffit pas. Une nouvelle source peut être appelée « utilisée par le projet » seulement après que son constat précis, sa décision, son chemin d'implémentation, l'action de l'apprenant, la preuve et les revendications exclues ont été ajoutés à `research-translation.json` et passent le research gate.
