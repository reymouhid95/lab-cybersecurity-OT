# Ce que la recherche a changé

C'est la page à lire quand quelqu'un demande : **« Qu'est-ce que les articles ont réellement apporté à ce projet ? »**

La réponse courte est que les articles n'ont pas fourni un modèle de mécanique LNG terminé. Ils ont changé six décisions de conception : coupler les domaines du navire, partir dans les scénarios des dépendances opérationnelles, garder le banc d'essai modulaire, exercer les fonctions PMS nommées, comparer trois conditions de preuve et tester les revendications de capteur avec un résidu physique.

Une citation ne compte comme utilisée que si le projet peut montrer cette chaîne :

> **résultat publié → décision d'ingénierie → implémentation → action de l'apprenant → preuve conservée → limite de revendication**

La version lisible par machine de cette chaîne est
[`research-translation.json`](research-translation.json). `tools/research_gate.py`
vérifie que chaque chemin et chaque expérience listés existent.

## Le projet en une minute

Le lab pose une question pratique d'incident :

> Une pompe Cargo indique **en marche**, mais le débit de transfert est **nul**. La commande est-elle fausse, le chemin de débit bloqué, la mesure biaisée, ou l'alimentation électrique indisponible ?

Un seul écran ne peut pas répondre à cela. L'apprenant doit comparer le processus dynamique, l'état du PLC, le trafic Modbus, la chronologie des alarmes et un contrôle physique indépendant. Les articles ci-dessous expliquent pourquoi le projet a été construit ainsi. Ils ne prouvent **pas** que cette implémentation fonctionne ; ce sont les propres expérimentations du projet qui doivent le faire.

## RT-CYBERSHIP-2019 — Coupler les domaines et étiqueter le réalisme

**Source.** Tam, Forshaw et Jones, *Cyber-SHIP: Developing Next Generation
Maritime Cyber Research Capabilities* (2019),
[DOI 10.24868/icmet.oman.2019.005](https://pearl.plymouth.ac.uk/secam-research/1531/).

**Résultat utilisé.** La recherche cyber maritime doit considérer les systèmes de navire connectés et faire un choix délibéré entre simulation, émulation et équipement réel.

**Décision prise ici.** Le Cargo, le PMS et les auxiliaires de propulsion ne sont pas trois démos sans rapport. `vessel/coordinator.py` couple leur dépendance électrique. Le contrat d'architecture étiquette aussi ce qui est une simulation dynamique, une émulation de protocole ou une implémentation logicielle réelle.

**Test apprenant.** Dans `EXP-PMS-GEN-TRIP`, montre l'ordre
trip du générateur → perte du disjoncteur → excursion fréquence/blackout →
conséquence sur le navire. Conserve l'état du PMS, l'état du navire, les alarmes et la capture Modbus.

**Limite.** Ce lab ne contient aucun matériel de passerelle de navigation et n'est pas un jumeau physique. Il n'hérite pas du réalisme d'équipement réel de Cyber-SHIP.

## RT-CYBERMAR-2021 — Partir d'une dépendance, pas d'une histoire d'attaque

**Source.** Jacq et al., *The Cyber-MAR Project: First Results and Perspectives
on the Use of Hybrid Cyber Ranges for Port Risk Assessment* (2021),
[article](https://www.cyber-mar.eu/wp-content/uploads/2021/09/Hybrid_cyber_range_use_for_port_risk_assessment.pdf).

**Résultat utilisé.** Cyber-MAR dérive des scénarios en étudiant les incidents, les actifs, les fonctions et les dépendances. Son scénario portuaire traite l'alimentation électrique comme un moteur parce que d'autres opérations en dépendent.

**Décision prise ici.** Le scénario intégré du navire commence par la disponibilité électrique. Le PMS reçoit la demande des pompes du Cargo et des auxiliaires de machinerie, et le Vessel Coordinator renvoie la disponibilité du bus à ces processus.

**Test apprenant.** Quand le Cargo ou la machinerie s'arrête, vérifie si l'événement initiateur était électrique avant de l'appeler une panne de contrôleur ou une cyberattaque.

**Limite.** Ce projet ne reproduit pas un port, la couche économétrique de Cyber-MAR, ni son range physique hybride.

## RT-MACYSTE-2023 — Utiliser des services remplaçables et des protocoles inspectables

**Source.** Longo et al., *MaCySTe: A virtual testbed for maritime
cybersecurity* (2023),
[DOI 10.1016/j.softx.2023.101426](https://crack-mcr.github.io/MaCySTe/).

**Résultat utilisé.** MaCySTe démontre qu'un banc d'essai maritime virtuel peut être assemblé à partir de composants modulaires réseau, scénario, logiciel-PLC, Modbus, attaque et surveillance.

**Décision prise ici.** L'architecture Compose utilise des services open-source remplaçables et produit du trafic Modbus réel. Ce projet ajoute ses propres modèles dynamiques Cargo, PMS et propulsion ainsi que ses règles de preuve, plutôt que de copier la portée de navigation de MaCySTe.

**Test apprenant.** Suis une valeur à travers Modelica → mappage I/O → Modbus → variable PLC → analyse de paquets. Puis utilise `EXP-UNEXPECTED-MODBUS-SOURCE` pour classer une connexion observée vis-à-vis de la politique de conduit déclarée.

**Limite.** Ceci n'est pas un fork de MaCySTe et ne revendique pas sa couverture RADAR, NMEA ou navigation intégrée. Un groupe de conteneurs n'est pas, en soi, une contribution de recherche.

## RT-LEE-PMS-2024 — Transformer les fonctions PMS en scénarios observables

**Source.** Lee, *Development of Hardware-in-the-Loop Simulation Test Bed to
Verify and Validate Power Management System for LNG Carriers* (2024),
[DOI 10.3390/jmse12071236](https://www.mdpi.com/2077-1312/12/7/1236).

**Résultat utilisé.** L'étude évalue un PMS de mécanique LNG avec des tests de scénario pour le partage de charge, le démarrage dépendant de la charge, la prévention du blackout et le comportement de charge préférentielle.

**Décision prise ici.** `PowerManagementPlant.mo` expose le chargement des générateurs, la réserve, la fréquence et l'état de blackout. `PowerManagement.st` implémente un démarrage du second générateur basé sur la réserve et un shedding séquencé des charges Cargo/hôtel.

**Test apprenant.** Établis le bus, ajoute la demande, déclenche la coupure d'un générateur et explique l'ordre des événements à partir de l'état conservé et des preuves d'alarme. `experiments/evaluate.py` doit rejeter une exécution qui manque l'intervention, la perte de disjoncteur, l'excursion ou l'effet en aval.

**Limite.** C'est du software-in-the-loop, pas l'appareil HIL de Lee. Les puissances nominales de 4500 kW, le profil de 60 Hz et les seuils sont des hypothèses pédagogiques du projet, pas des valeurs de l'article. Le projet ne revendique pas remplacer un essai d'acceptation en usine.

## RT-MULLER-2022 — Comparer les conditions de preuve avant de revendiquer une amélioration

**Source.** Mueller, Ziras et Heussen, *Assessment of Cyber-Physical Intrusion
Detection and Classification for Industrial Control Systems* (2022),
[DOI 10.1109/SmartGridComm52983.2022.9961010](https://arxiv.org/abs/2202.09352).

**Résultat utilisé.** Sur le jeu de données de l'article, combiner les caractéristiques de processus physique et de réseau a amélioré la classification par rapport à un homologue réseau seul et a soutenu l'analyse conjointe des attaques et des pannes.

**Décision prise ici.** Le capstone exige trois conditions séparées : réseau seul, processus seul et inter-couches. `config/detection-claims.json` interdit de dire que ce projet « surpasse la surveillance réseau seule » tant que des exécutions contrôlées répétées n'étayent pas cette affirmation.

**Test apprenant.** Étudie le même événement dans les trois conditions de preuve. Note l'ordre correct des événements, les conclusions étayées et l'incertitude non résolue ; ne note ni la confiance ni le style d'écriture.

**Limite.** Le résultat de performance publié appartient au jeu de données et aux détecteurs de l'article. Ce projet a actuellement une hypothèse et un protocole de comparaison — pas un résultat positif.

## RT-GHAEINI-2018 — Vérifier un capteur vis-à-vis du comportement physique attendu

**Source.** Ghaeini et al., *State-Aware Anomaly Detection for Industrial
Control Systems* (2018),
[DOI 10.1145/3167132.3167305](https://tippenhauer.de/publication/ghaeini-18-stateaware/ghaeini-18-stateaware.pdf).

**Résultat utilisé.** L'article montre comment le comportement de processus attendu et les résidus dépendants de l'état peuvent détecter des déviations qu'un seul capteur ou une seule vue du trafic ne peut pas expliquer.

**Décision prise ici.** `security/process_residual.py` estime indépendamment le débit du Cargo à partir de l'évolution du niveau de la cuve source et le compare au débit rapporté. Le résidu qui en résulte est stocké séparément de la capture Modbus.

**Test apprenant.** Dans `EXP-CARGO-SENSOR-BIAS`, injecte un biais de débit déterministe et décide si la commande, le retour de l'équipement, l'inventaire des cuves et le débit mesuré sont toujours d'accord.

**Limite.** Le projet implémente un simple résidu de bilan de masse avec un seuil pédagogique fixe. Ce n'est pas le détecteur CUSUM dépendant de l'état de l'article, il n'utilise aucun modèle entraîné et n'a validé aucune limite d'alarme opérationnelle.

## D'où viennent les références d'ingénierie plutôt que les articles ?

Les articles de recherche façonnent l'expérimentation et l'architecture. Les références d'ingénierie publiques contraignent le vocabulaire du domaine et les relations d'équipement sélectionnées :

| Référence | Ce qu'elle ancre | Ce qui reste une hypothèse du projet |
|---|---|---|
| Exemple typique Wärtsilä de vraquier LNG de 138,000 m³ | Quatre cuves à membrane et deux pompes immergées de 1700 m³/h par cuve | Hauteur manométrique agrégée du bloc de pompes, efficacité, densité et géométrie des cuves |
| Matériel ABB PEMS et Kongsberg K-Chief | Rôles PMS/automatisation maritime et concepts d'architecture distribuée | Deux générateurs de 4500 kW, le profil de 60 Hz et la dynamique simplifiée |
| Guidage SIGTTO sur les HMI/alarmes du Cargo | Affichages centrés sur la tâche, rationalisation des alarmes et modèle mental de l'opérateur | Priorités, délais, seuils et implémentation d'écran exacts |
| NIST SP 800-82 Rev. 3 et IACS UR E26 | Segmentation, conduits contrôlés et contexte de cyber-résilience maritime | Sous-réseaux du lab, règles de politique et tout statut de conformité |

Voir le [registre des sources](source-registry.md) pour les liens exacts. Aucune de ces références ne transforme un paramètre pédagogique en données de navire.

## Faits du modèle, hypothèses et exclusions

| Domaine | Ancre publique | Relation pédagogique implémentée | Délibérément non revendiqué |
|---|---|---|---|
| Cargo | Huit pompes de 1700 m³/h dans un exemple public de navire | Un bloc de pompes agrégé, dynamique valve/débit et bilan de masse des cuves | P&ID fournisseur, thermodynamique cryogénique ou un navire spécifique |
| PMS | Fonctions maritimes de générateur, disjoncteur, réserve et gestion de charge | Équilibre fréquence/charge à deux générateurs simplifié et shedding séquencé | Coordination de protection, détail phase-angle/AVR ou fidélité HIL |
| Propulsion | Concepts maritimes de pré-lubrification, de refroidissement et de sécurité moteur | Arbre principal mécanique plus auxiliaires alimentés électriquement | Arbre principal sur le bus PMS, puissances nominales fournisseur ou thermodynamique complète du moteur |
| Réseau | Zones OT, conduits et principes d'application | Sous-réseaux privés déterministes et chemins Modbus déclarés | Relevé du réseau du navire, comportement du pare-feu fournisseur ou conformité IACS |

## Qu'est-ce qui réfuterait l'histoire de recherche du projet ?

Le projet ne devrait revendiquer aucune contribution si l'un de ces points reste vrai après la mise en service :

1. les domaines couplés ne produisent pas de conséquence en aval répétable ;
2. un évaluateur passe sans les preuves exigées par son hypothèse ;
3. la condition inter-couches n'améliore pas la mesure de reconstitution pré-déclarée par rapport à la condition réseau seul ;
4. le résidu du Cargo ne peut pas distinguer le biais déclaré des exécutions saines ;
5. un autre apprenant ne peut pas reproduire le résultat à partir de l'enregistrement d'exécution conservé.

C'est la différence entre une question de recherche et du langage marketing.
