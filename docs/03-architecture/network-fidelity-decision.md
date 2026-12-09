# Décision de fidélité réseau — Préserver la baseline, ajouter une extension auditable du plan de données

## Décision

Le runtime canonique reste **Docker Compose v2 + systemd**.

La prochaine phase de fidélité réseau est une **extension facultative**, pas un runtime de remplacement :

- **Containerlab 0.77.0** pour une topologie veth/liens explicite quand l'appartenance au pont Docker ne suffit plus à enseigner le chemin ;
- **Routage statique du noyau Linux** pour les zones routées ;
- **nftables** pour le refus par défaut et l'application stateful des conduits ;
- **Miroir Open vSwitch** uniquement si une expérience exige réellement un point d'observation passif de type SPAN/TAP ;
- **FRRouting n'est pas retenu** à moins que le routage dynamique devienne lui-même un objectif d'apprentissage/recherche documenté.

Cette décision est encodée dans `network/fidelity-contract.json` et est **runtime-unvalidated** tant que les portes d'acceptation NF-A à NF-G n'ont pas été exécutées sur le serveur cible.

## Pourquoi changer quoi que ce soit ?

La topologie Compose actuelle donne au projet des identités d'extrémité déterministes, des ponts Docker isolés, des captures de protocoles et des expériences inter-couches stables. Elle ne **prouve** pas un chemin réellement routé / refus par défaut entre zones OT. L'appartenance à un réseau Docker est une segmentation utile pour un lab logiciel, mais ce n'est pas la même chose que forcer un flux inter-zones à travers un point d'application de politique.

L'écart de fidélité est donc spécifique :

> préserver la vérité terrain des expériences processus/commande existantes tout en rendant certains chemins inter-zones explicites, routables, refusés par défaut, observables et récupérables.

NIST SP 800-82 Rev. 3 décrit la segmentation à l'aide de niveaux/tiers/zones, l'utilisation de DMZ comme limites d'application, et des moteurs de politique qui n'autorisent que les communications cartographiées/autorisées. Cela soutient le **principe d'architecture**, pas le sous-réseau exact du lab ni l'implémentation de pare-feu.

IACS UR E26 est également un contexte maritime pertinent car il vise l'intégration sécurisée des IT et OT à bord des navires à travers la conception, la construction, la mise en service et l'exploitation. Le lab l'utilise uniquement comme motivation de conception. **Rien dans cette extension n'est une affirmation de conformité IACS.**

## Pourquoi Containerlab, mais seulement comme extension ?

Containerlab coche une exigence d'une manière particulièrement bien adaptée : son type `ext-container` peut attacher des liens à des conteneurs créés et détenus par un autre orchestrateur. Cela signifie que Compose peut rester responsable du cycle de vie d'OpenPLC, des E/S, du processus, du historian et de l'HMI, tandis que Containerlab n'est utilisé que pour ajouter des interfaces de plan de données explicites.

Containerlab 0.77 a aussi introduit `apply`, qui peut réconcilier les changements de topologie pris en charge avec un lab en cours d'exécution au lieu de toujours le détruire et le redéployer.

Cela ne fait **pas** de Containerlab la baseline du daemon. Les interfaces supplémentaires sont liées à la durée de vie du conteneur et du namespace réseau. La documentation Linux-container de Containerlab elle-même prévient que les interfaces non `eth0` peuvent être perdues quand un conteneur redémarre. Une plateforme de recherche 24/7 doit donc prouver la réconciliation après redémarrage avant que cette extension soit acceptée.

C'est exactement pourquoi le projet maintient le mode Compose existant exécutable indépendamment.

## Pourquoi pas GNS3 comme extension de référence ?

GNS3 est précieux quand la cible d'apprentissage est un appareil réseau émulé ou une topologie construite autour de nœuds QEMU/VM/réseau. Sa propre documentation Docker explique que les conteneurs Docker sont traités comme des machines virtuelles légères et que GNS3 **n'est pas conçu pour contrôler une infrastructure de conteneurs réelle**.

Cela correspond mal à un projet dont le système OT exécutable existe déjà en tant qu'application Compose et dont les preuves d'expérience dépendent de ces conteneurs-là exactement.

GNS3 reste utile plus tard si un appareil réseau spécifique ou un comportement de constructeur devient l'objet d'étude.

## Pourquoi pas EVE-NG comme extension de référence ?

EVE-NG est similairement utile pour des labs réseau centrés sur les appareils. Sa documentation indique explicitement qu'elle ne fournit pas d'images de constructeur protégées par le droit d'auteur ; les utilisateurs doivent préparer leurs propres images obtenues légalement.

Le lab LNG central est conçu pour être reproductible à partir de composants publics/ouverts. Exiger des images de pare-feu/routeur de constructeur ajouterait une charge de licence et de distribution sans répondre à un besoin de recherche actuel.

EVE-NG peut rester un **environnement de comparaison d'appareils de constructeur** facultatif quand l'utilisateur dispose d'une image licite et que l'expérience pose une question spécifique à un constructeur.

## Application des politiques : nftables, pas un « pare-feu industriel » fictif

La première implémentation d'application doit utiliser **nftables** sous Linux parce que la question à laquelle nous devons répondre est simple et testable :

> Un flux déclaré est-il passé, et un flux non déclaré a-t-il échoué, à la limite prévue ?

nftables prend en charge le filtrage stateful via le tracking de connexions et les politiques de refus par défaut. Il permet au lab d'implémenter la sémantique de politique sans prétendre qu'un nœud Linux générique est un FortiGate, Hirschmann, Tofino, Cisco Secure Firewall ou un autre appareil industriel.

L'étiquette publiée doit donc être **point d'application de politique logiciel** ou **pare-feu nftables**, pas « pare-feu industriel », sauf si un vrai appareil de constructeur est réellement sous test.

## Routage : garde-le ennuyeux tant que le routage n'est pas la leçon

Le routage statique Linux suffit pour les premières expériences de zones routées. Ajouter BGP, OSPF ou FRR juste pour rendre la topologie plus avancée ajouterait des modes de défaillance et un état de configuration sans améliorer les expériences de sécurité Cargo/PMS/propulsion.

FRR n'est justifié que quand une question de recherche l'exige, par exemple :

- la convergence et les défaillances de routes ;
- les changements dynamiques de chemin ;
- l'attaque et la détection au niveau des protocoles de routage ;
- le comportement de chemin routé redondant.

D'ici là, **pas de FRR**.

## Surveillance passive : n'ajoute pas OVS juste parce que SPAN a l'air réaliste

Le lab actuel peut capturer dans des namespaces et interfaces réseau connus. C'est déjà une preuve solide pour beaucoup d'expériences.

Si une future expérience exige un capteur démontrablement passif qui reçoit du trafic en miroir depuis un autre chemin, Open vSwitch est le candidat préféré car sa configuration officielle supporte un port de sortie miroir/SPAN. Containerlab peut connecter des nœuds à un pont OVS pré-créé.

Cependant OVS devient un composant hôte stateful de plus. Il n'est donc admis que si l'exigence de l'expérience le demande :

> le capteur de surveillance doit observer une copie du trafic sans être une dépendance de transmission en ligne (inline).

Tant que cette exigence n'est pas éprouvée, la capture via namespace/interface reste la baseline la plus simple.

## Limite d'architecture

```text
CANONICAL MODE
Compose + systemd
  ├─ process / I/O / PLC / OPC UA / historian / HMI
  ├─ deterministic Docker-network identities
  └─ existing packet/evidence tooling

OPTIONAL NETWORK-FIDELITY MODE
Compose still owns the OT services
  + Containerlab adds explicit dataplane links
  + Linux routing forces selected inter-zone paths
  + nftables enforces declared conduits
  + optional OVS mirror feeds a passive sensor
```

L'autorisation donnée à l'extension est d'ajouter **des liens et de l'application**, pas de créer un second inventaire faisant autorité des adresses IP PLC/E/S. `docker-compose.yml` et `security/conduits.json` restent la vérité terrain actuelle des extrémités et des conduits.

## L'acceptation est une preuve, pas un rendu de topologie

Une capture d'écran de topologie n'est pas un PASS. L'extension n'est acceptée que quand NF-A à NF-G dans `network/fidelity-contract.json` sont testées sur un serveur cible capable de Docker.

Les preuves minimales incluent :

1. la baseline passe toujours sans l'extension ;
2. l'inventaire exact des interfaces et liens après attachement ;
3. la capture de paquets du flux autorisé ;
4. les preuves de log et de compteur de politique du flux refusé ;
5. les preuves des chemins Modbus et OPC UA attendus ;
6. les preuves de réconciliation après redémarrage du service ;
7. les preuves de panne et de récupération de la passerelle et de la politique ;
8. si activé, la preuve que le capteur en miroir est passif et non en ligne (inline).

## Ce qui n'est volontairement pas encore implémenté

Ce dépôt ne livre **pas** encore de topologie Containerlab active ni de jeu de règles nftables dans le daemon de référence. Nous n'avons pas de cible capable de Docker dans l'environnement de build actuel, donc ajouter une topologie qui n'a jamais été attachée, redémarrée et testée en panne créerait une fausse confiance.

La prochaine étape d'implémentation sur le serveur cible est une tranche verticale minimale :

```text
one existing Compose service
→ one explicit extension interface
→ one routed boundary
→ one allowed conduit
→ one denied control flow
→ PCAP + nftables evidence
→ restart the service
→ reconcile
→ repeat the evidence check
```

Ce n'est qu'une fois que cette tranche verticale passe que le pattern doit être étendu à la topologie complète DMZ/constructeur/OT.

## Sources examinées pour cette décision

- NIST SP 800-82 Rev. 3, *Guide to Operational Technology (OT) Security*: https://csrc.nist.gov/pubs/sp/800/82/r3/final
- IACS UR E26, *Cyber resilience of ships*: https://iacs.org.uk/resolutions/unified-requirements/ur-e/ur-e26-new
- Containerlab external-container kind: https://containerlab.dev/manual/kinds/ext-container/
- Containerlab 0.77 release / `apply`: https://containerlab.dev/rn/0.77/
- Containerlab Linux-container behavior: https://containerlab.dev/manual/kinds/linux/
- GNS3 Docker support: https://docs.gns3.com/docs/emulators/docker-support-in-gns3
- EVE-NG image-loading guidance: https://www.eve-ng.net/index.php/documentation/howtos/
- nftables stateful filtering: https://wiki.nftables.org/wiki-nftables/index.php/Matching_connection_tracking_stateful_metainformation
- Open vSwitch SPAN/mirroring: https://docs.openvswitch.org/en/stable/faq/configuration/
- Containerlab OVS bridge kind: https://containerlab.dev/manual/kinds/ovs-bridge/
