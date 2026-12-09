# 03 — Les fondations OT que tu dois pouvoir expliquer

## Pourquoi c'est important

La plupart des confusions en OT commencent quand commande, sortie, retour et mesure sont traités comme la même chose.

## Visite visuelle — concepts réels du matériel maritime

Inspecte le matériel et les documents d'approbation de type du K-Chief, et note la présence d'E/S analogiques/numériques à distance ainsi que de passerelles : https://www.kongsberg.com/maritime/contact/certificates/product-certificates/american-bureau-of-shipping-24-00t2541233-pda-cc/

Ensuite, ouvre les spécifications Modbus officielles : https://www.modbus.org/modbus-specifications

## Accroche mémoire

```text
COMMAND = what we want
OUTPUT  = what we drive
FEEDBACK= what equipment says it did
MEASURE = what the process actually looks like
```

## Exemple résolu — pompe

![Correspondance des signaux Cargo, des unités du modèle physique jusqu'à la valeur du registre et aux unités d'ingénierie du PLC](../assets/visuals/flow-signal.svg)

La figure utilise des valeurs de calcul, pas un échantillon capturé. Avant de comparer deux écrans, compare leurs unités : 0.5 m³/s et 1800 m³/h sont le même débit. Suis la [leçon sur les signaux](../02-ot-foundations/signals-and-io.md) pour la correspondance exacte des registres.

Suppose :

```text
Pump command  = ON
Pump output   = ON
Pump feedback = ON
Flow          = 0
```

Ce n'est **pas** le même problème que :

```text
Pump command  = ON
Pump output   = ON
Pump feedback = OFF
Flow          = 0
```

Le premier peut indiquer un chemin hydraulique bloqué ou une mesure de débit trompeuse. Le second pointe vers une défaillance d'équipement, d'actionneur ou de retour.

## Cycle de balayage du PLC

Un balayage PLC simplifié est :

```text
READ INPUTS → EXECUTE LOGIC → WRITE OUTPUTS → REPEAT
```

La synchronisation compte. Un PLC ne « réfléchit » pas une seule fois ; il évalue en permanence l'état courant.

## Interlock vs permissive vs alarm vs trip

- **Permissive :** condition requise avant qu'une action soit autorisée.
- **Interlock :** logique qui empêche ou altère l'action parce que les conditions sont incorrectes.
- **Alarm :** information qui demande l'attention.
- **Trip :** action de protection qui amène l'équipement ou le processus vers un état plus sûr.

## Action de laboratoire

Ouvre :

- `openplc/cargo/CargoControl.st`
- `io_emulator/configs/cargo.json`
- `plant/configs/cargo.json`

Choisis un signal et suis-le à travers les trois fichiers.

## Explique-le en 60 secondes

Explique commande vs retour en utilisant la vanne Cargo, et donne une raison pour laquelle un retour indépendant compte pour une investigation en cybersécurité.

## Aller plus loin

- [OT From Zero](../02-ot-foundations/ot-from-zero.md)
- [Signals and I/O](../02-ot-foundations/signals-and-io.md)
- [Safety vs Control](../02-ot-foundations/safety-vs-control.md)
