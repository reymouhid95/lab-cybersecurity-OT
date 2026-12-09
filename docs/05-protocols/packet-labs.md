# Laboratoires de paquets — du message de protocole à la conséquence de processus

Une capture de paquets n'est utile que si elle peut être reliée à un tag de contrôleur et à une conséquence de processus.

## Pourquoi la capture utilise des sidecars de namespace

Un conteneur attaché au même bridge Docker n'est **pas automatiquement un TAP passif** pour le trafic unicast entre autres conteneurs.

Le lab utilise donc des sidecars de capture qui partagent le namespace réseau du service I/O ou PLC réel :

```text
capture-cargo-io  ↔ network namespace of cargo-io
capture-cargo-plc ↔ network namespace of openplc-cargo
```

Cela rend la preuve de paquets représentative du conduit logiciel étudié.

## Filtres d'affichage Wireshark

Filtres de départ utiles :

```text
modbus
```

```text
tcp.port == 5020
```

```text
opcua
```

Ne t'arrête pas au filtre. Décode l'opération et mappe-la au contrat I/O.

## Lab 1 — mise en service du Modbus Cargo

Terminal A :

```bash
./labctl build
./labctl capture cargo modbus
```

Terminal B :

```bash
./labctl demo cargo
```

Ouvre :

```text
evidence/live/cargo/modbus.pcap
```

Construis une fiche de paquet :

```text
packet timestamp
→ source/destination
→ Modbus function
→ object/address
→ raw value
→ generated I/O map
→ plant variable
→ process response
```

Le contrat généré est :

```text
docs/08-reference/generated-io-map.md
```

## Lab 2 — défaut de mesure ou défaut d'équipement

Capture le Modbus du Cargo, puis lance :

```bash
./labctl demo cargo-fault
```

Le scénario produit deux anomalies volontairement différentes :

### Biais du transmetteur de débit

```text
true modeled flow remains physically consistent
but
reported measured flow is biased
```

Utilise la vitesse de variation du niveau de cuve et l'état de l'API de processus pour distinguer l'intégrité de la mesure des performances de la pompe.

### Panne du banc de pompes

```text
pump target → zero
pump speed decays
actual flow decays
measured flow follows
```

Compare la commande réseau avec la réponse du modèle physique.

## Lab 3 — chemin de contrôle du PLC Cargo

Après la mise en service d'OpenPLC, répète la capture pendant que le **PLC** démarre le transfert.

Annote maintenant :

```text
PLC control decision
→ Modbus request
→ I/O state
→ process response
→ feedback read
→ next PLC scan/state
```

Compare avec la mise en service avant PLC. Le client/source et la séquence de commandes doivent changer, car le PLC détient maintenant le chemin de contrôle.

## Lab 4 — OPC UA

Démarre :

```bash
./labctl capture cargo opcua
```

Connecte FUXA, Telegraf ou un navigateur OPC UA au PLC Cargo.

Étudie :

- la session TCP,
- l'établissement SecureChannel/session,
- la politique et le mode de sécurité,
- le comportement certificat/authentification,
- la temporisation publish/read,
- la différence entre métadonnées de protocole et visibilité du payload chiffré.

Si le chiffrement OPC UA est activé, tu ne dois **pas** attendre que Wireshark révèle chaque valeur de processus. La leçon devient la politique de confiance, les certificats, les métadonnées de point d'accès et les logs serveur/client.

## Lab 5 — déclenchement du générateur PMS

Capture :

```bash
./labctl capture pms modbus
```

Défaut processus/I/O avant PLC :

```bash
./labctl demo pms-trip
```

Puis répète après la mise en service du PLC PMS afin que le contrôleur puisse exécuter la logique de démarrage du générateur et de délestage.

Corrélise :

```text
generator trip
→ breaker/ready state
→ frequency response
→ PLC under-frequency logic
→ load-shed write
→ process recovery
```

## Lab 6 — événement d'huile de lubrification de la propulsion

```bash
./labctl capture propulsion modbus
./labctl demo propulsion-lube
```

La mise en service avant PLC prouve la transition d'état de l'usine. Après la mise en service d'OpenPLC, répète via le PLC et identifie la transition de sortie de protection.

## Lab 7 — altération du refroidissement de la propulsion

Terminal A :

```bash
./labctl capture propulsion modbus
```

Terminal B :

```bash
./labctl demo propulsion-cooling
```

Le scénario déterministe avant PLC établit une charge soutenue, active la
bobine réservée à l'instructeur 21 et échoue sauf si l'entrée discrète 2
(`highCoolantTemp`) devient vraie. Corrélise l'écriture de bobine, la tendance
du registre et la transition de seuil avec
`evidence/live/propulsion/pre-plc-cooling-timeline.jsonl`.

Cette démonstration en I/O direct ne prouve pas l'arrêt de protection. Après la
mise en service d'OpenPLC, répète l'intervention enregistrée
`EXP-PROP-COOLING-FAULT` pendant que le PLC détient `engineEnable` ; la chaîne
causale acceptée ne se termine que lorsque l'état d'activation, visible ensuite
par le PLC, devient faux.

## Analyse hors-ligne Zeek

Une fois qu'un PCAP Modbus existe :

```bash
./labctl zeek cargo
```

Le projet charge l'analyseur Modbus de Zeek plus :

```text
known-masters-slaves
track-memmap
```

Les sorties utiles peuvent inclure :

```text
conn.log
modbus.log
known_modbus.log
modbus_register_change.log
```

`modbus.log` inclut l'heure de la requête, l'identifiant de connexion, l'ID de transaction, l'unité, le nom de la fonction, la direction requête/réponse et le statut d'exception. `modbus_register_change.log` aide à examiner les changements de registres de maintien lorsque le script de politique peut les suivre.

Références Zeek officielles :
- https://docs.zeek.org/en/current/scripts/base/protocols/modbus/main.zeek.html
- https://docs.zeek.org/en/lts/scripts/policy/protocols/modbus/known-masters-slaves.zeek.html

Zeek est une **couche d'analyse**, pas la source de la vérité de processus.

## Fiche de paquet

| Champ | Valeur |
|---|---|
| Horodatage | |
| Source / destination | |
| Ports TCP | |
| Transaction ID | |
| Unit ID | |
| Fonction | |
| Requête / réponse | |
| Adresse/objet | |
| Valeur brute | |
| Valeur d'ingénierie | |
| Tag PLC | |
| Signification opérationnelle | |
| Réponse processus attendue | |
| Réponse processus observée | |

Un labo de paquets est complet quand l'apprenant peut expliquer pourquoi le message compte sans se contenter de dire « c'est une écriture Modbus ».
