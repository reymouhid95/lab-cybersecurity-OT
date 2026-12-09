# Signaux et E/S : suis une valeur du début à la fin

Une **commande** est ce que l'automate demande. Un **retour** décrit l'état de
l'équipement. Une **mesure** décrit une grandeur du processus. Confondre ces trois
rend la mise en service et l'investigation d'incident plus difficiles.

## Commençons par la valve Cargo

| Grandeur | Objet du lab | Signification |
|---|---|---|
| Ouverture demandée | Holding register 0 → `valveCommand` | La valeur brute 1000 demande une ouverture normalisée de 1.0 |
| Ouverture réelle | Input register 4 ← `valvePosition` | Réponse physique du modèle pédagogique ; le déplacement prend du temps |
| Indication totalement ouverte | Discrete input 0 ← `valveFeedback` | Une condition de retour booléenne |
| Demande de marche de la pompe | Coil 0 → `pumpCmd` | Une commande, pas une preuve de rotation ni de mouvement de liquide |
| Indication pompe en marche | Discrete input 1 ← `pumpFeedback` | Retour d'équipement, pas une mesure de débit indépendante |

Les entrées et les sorties sont nommées par rapport à l'automate : il lit les
mesures et les retours, et écrit les commandes. Le service E/S logiciel expose ces
objets au client Modbus. Sa connexion HTTP échange les commandes et l'état avec le
runtime FMU.

Dans le programme Cargo mis en service, `DO_Pump` requiert `Permit_Transfer` et
`DI_ValveOpenFB`. La démo de mise en service directe utilise des actions
chronométrées et contourne cette logique. Une démo réussie n'établit donc pas que
la condition (permissive) de l'automate fonctionne.

## Signal détaillé : 0.5 m³/s devient la valeur de registre 1800

![Conversion d'unité du débit Cargo à travers les E/S logicielles, le PLC et la supervision](../assets/visuals/flow-signal.svg)

Ceci est un exemple numérique détaillé, pas un échantillon d'exécution.

1. Le FMU Cargo expose `flowMeasured` en **m³/s**.
2. La configuration E/S la mappe sur **input register 2**, avec l'échelle **1/3600**.
3. L'émulateur encode `raw = round(model_value / scale)` : 0.5 × 3600 = **1800**.
4. Le PLC lit `AI_Flow_m3h = 1800` et applique `INT_TO_REAL`.
5. `Flow_m3h = 1800.0` est publié via l'identité OPC UA mise en service.

Le PLC ne multiplie **pas** à nouveau par 3600. Son entrée est déjà en m³/h
entiers. La conversion du modèle vers le registre arrondit à un entier : de
petites différences inférieures à un pas de registre peuvent être de la
quantification plutôt qu'un capteur défaillant. N'attends pas que des
échantillons obtenus à des moments différents soient identiques pendant un
transitoire.

**Vérification de la source :** l'implémentation est dans
[configuration E/S Cargo](https://github.com/Alqaly/lng-carrier-ot-cybersecurity-lab/blob/main/io_emulator/configs/cargo.json),
l'[encodeur E/S](https://github.com/Alqaly/lng-carrier-ot-cybersecurity-lab/blob/main/io_emulator/server.py)
et [CargoControl.st](https://github.com/Alqaly/lng-carrier-ot-cybersecurity-lab/blob/main/openplc/cargo/CargoControl.st).
Utilise la [carte générée](../08-reference/generated-io-map.md) lors de la
configuration des adresses.

## Ne confonds pas les quatre espaces d'objets Modbus

| Objet | Utilisation dans ce lab | Fonction exemple |
|---|---|---|
| Coil | Commande booléenne / entrée de défaut | FC05 écrit une bobine |
| Discrete input | Retour / condition booléenne | FC02 lit les entrées discrètes |
| Holding register | Commande numérique / entrée de défaut | FC06 écrit un registre |
| Input register | Mesure numérique | FC04 lit les registres d'entrée |

L'adresse zéro peut exister dans les quatre espaces avec des significations
différentes. Ce dépôt utilise **des adresses de protocole à base zéro**. Certains
outils d'ingénierie affichent des références à base un comme 30001/40001 ; vérifie
la convention de l'outil avant de saisir une carte. Ne mets pas une référence
d'affichage dans un champ qui attend l'offset brut du protocole.

![Lecture Modbus FC04 construite du registre d'entrée 2](../assets/visuals/modbus-flow-read.svg)

La réponse Modbus contient une valeur numérique, pas ses unités d'ingénierie.
`07 08` est l'hexadécimal 0x0708 = 1800. Dans ce mappage Cargo, il représente
m³/h. Dans une autre installation, ce même entier brut pourrait signifier quelque
chose de complètement différent.

## Où se place le 4–20 mA ?

Un émetteur analogique physique peut convertir une grandeur mesurée en courant.
Un module d'entrée analogique convertit ce courant en valeur numérique. Ce lab
logiciel ne génère pas de boucle de courant électrique ; il modélise la valeur de
processus et son encodage numérique.

Pour un émetteur linéaire hypothétique 0–2000 m³/h :

```text
flow = (current_mA - 4) / 16 × 2000 m³/h
```

| Courant | Fraction de la plage | Débit |
|---|---:|---:|
| 4 mA | 0% | 0 m³/h |
| 8 mA | 25% | 500 m³/h |
| 12 mA | 50% | 1000 m³/h |
| 16 mA | 75% | 1500 m³/h |
| 20 mA | 100% | 2000 m³/h |

La plage de cet émetteur illustratif **n'est** pas la plage pleine échelle
configurée du registre Cargo. Les deux exemples enseignent des conversions
différentes : la mise à l'échelle physique du courant versus le mappage d'unités
numérique de ce projet.

## Diagnostique un désaccord

Suppose que l'API processus affiche `flowMeasured=0.5`, que le PLC affiche
`Flow_m3h=1800` et que l'HMI affiche zéro.

Les deux premiers s'accordent après conversion. Ensuite, inspecte le NodeId OPC UA
découvert en direct par l'HMI, la Quality, l'horodatage et les unités affichées.
Ne change pas l'équation du processus pour faire paraître correct un affichage
lié incorrectement.

Si `flow` et `flowMeasured` du modèle divergent, inspecte le retard de mesure et
le biais du capteur. Le premier est la référence de débit réel du modèle
pédagogique ; le second est le canal mesuré transmis au registre. Dans une vraie
installation, une vérité de débit indépendante n'est pas automatiquement
disponible.

## Entraîne-toi avant de continuer

- Un registre de débit Cargo lit 900. Que devrais-tu comparer avec l'API du modèle ?
- La commande de valve est 1000 mais la position est 300. Qu'est-ce qui est demandé et qu'est-ce qui est observé ?
- Pourquoi le retour de la pompe peut-il être vrai alors que le débit reste faible ?

**Réponses :** 900 m³/h = 0.25 m³/s. La valve est demandée totalement ouverte
mais est actuellement à une ouverture normalisée de 0.3 ; le déplacement, un
défaut ou des données périmées nécessitent une investigation. Le retour de la
pompe seul n'établit ni un chemin hydraulique ouvert ni une mesure de débit
fidèle. Compare des preuves de processus indépendantes.

Ensuite, rassemble ces observations dans la
[première investigation Cargo](../06-scenarios/first-cargo-investigation.md).
