# Modbus TCP

## Visite visuelle

Ouvre les spécifications de la Modbus Organization pendant que tu lis ce chapitre : https://www.modbus.org/modbus-specifications

Puis capture une transaction de ce lab et décode-la dans Wireshark. Le paquet réel est le visuel principal : Ethernet → IP → TCP → MBAP → fonction → adresse → donnée → signification de processus.

Les spécifications officielles sont publiées par la Modbus Organization.

## Ce que Modbus résout

Il donne aux clients et aux serveurs un modèle de données simple pour :

- les bobines,
- les entrées discrètes,
- les registres d'entrée,
- les registres de maintien.

## Structure de Modbus TCP

```text
Ethernet
  ↓
IP
  ↓
TCP
  ↓
MBAP header
  ↓
Function code + data
```

## En-tête MBAP

Contient :
- Transaction Identifier
- Protocol Identifier
- Length
- Unit Identifier

## Fonctions utilisées dans le lab

- FC01 — Read Coils
- FC02 — Read Discrete Inputs
- FC03 — Read Holding Registers
- FC04 — Read Input Registers
- FC05 — Write Single Coil
- FC06 — Write Single Register

## Pourquoi la carte des périphériques compte

L'adresse `0` n'a pas de signification universelle.

Dans notre périphérique d'I/O virtuel :

```text
Input Register 0 = source level
```

parce que **nous définissons et documentons cette carte I/O**.

Sur un vrai périphérique, le manuel du fabricant fait foi.

## Démarche Wireshark

Capture :

```bash
tcpdump -nn -s0 -w evidence/modbus.pcap tcp port 5020
```

Ouvre dans Wireshark :

```text
modbus
```

Corrélise une écriture et une lecture avec le modèle de processus.

## Exemple résolu — lire le flux Cargo

Dans ce lab, le Cargo Input Register 2 représente le flux de transfert mesuré décalé. La configuration I/O définit l'échelle brute.

Le lecteur doit tracer :

```text
Modelica flowMeasured
→ Cargo I/O Input Register 2
→ Modbus FC04 response
→ OpenPLC AI_Flow_m3h
→ Flow_m3h engineering value
→ OPC UA/HMI/historian
```

Capture le paquet, localise le code de fonction 04 et les octets de registre renvoyés, puis compare la valeur décodée avec `curl http://127.0.0.1:8100/state`.

## Ré-explication en 60 secondes

Explique pourquoi `Input Register 2` signifie le flux Cargo **uniquement dans ce contrat I/O**, et pas de manière générale dans Modbus.

## À retenir

**Modbus porte une opération sur un objet de données ; la carte des périphériques lui donne une signification physique.**

## Explique-le en 60 secondes

Explique une réponse FC04 capturée, d'Ethernet jusqu'à la valeur du registre puis jusqu'à la variable de processus.
