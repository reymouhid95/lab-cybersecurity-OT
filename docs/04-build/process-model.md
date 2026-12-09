# Modèle de processus Cargo — De la référence LNG aux équations exécutables

## Visite visuelle

Pour le contexte LNG réel, utilise le matériel cargo/ESD de Wärtsilä Gas Solutions et SIGTTO. Pour le modèle exécutable, trace les sorties Modelica réelles d'une exécution : position de valve, vitesse de pompe, débit mesuré, niveau de citerne de navire et demande électrique de la pompe.

Référence : https://www.wartsila.com/marine/products/gas-solutions

L'installation Cargo exécutable est un **modèle pédagogique dynamique**, pas une collection de valeurs scriptées.

## Ancrage dans le réel

La référence publique de Wärtsilä pour un méthanier typique de 138 000 m³ décrit quatre citernes cargo à membrane avec deux pompes immergées électriques de 1700 m³/h par citerne. Cela donne un ancrage matériel public de :

```text
4 tanks × 2 pumps × 1700 m³/h = 13,600 m³/h
```

Le modèle logiciel agrège ce parc de huit pompes en un seul train de transfert équivalent. La référence publique ancre le **concept de capacité** ; la hauteur de pompe, le rendement, la géométrie des citernes et les constantes de temps de commande sont explicitement des hypothèses pédagogiques.

Référence officielle :
https://www.wartsila.com/encyclopedia/term/cargo-handling-equipment-of-a-typical-138-000m3-lng-tanker

## Ce que contient le modèle

```text
Source tank
    │
    ▼
Equivalent cargo pump bank
    │
    ▼
Motorized transfer valve
    │
    ▼
Destination tank
```

L'état et les valeurs mesurées incluent :

- le niveau de citerne source/destination,
- la pression hydrostatique pédagogique source/destination,
- le débit agrégé réel,
- le débit mesuré avec retard,
- la vitesse du parc de pompes,
- la position de valve,
- la demande électrique de la pompe,
- les conditions high-high / low-low.

## Dynamique de pompe

Une pompe commandée ne saute pas instantanément à 100 % de vitesse :

```text
d(pumpSpeed)/dt = (target - pumpSpeed) / τpump
```

La cible devient zéro si :

- la puissance est indisponible,
- une panne de pompe d'instructeur est active,
- la commande est retirée.

Cela rend un événement du système de puissance visible comme un transitoire Cargo physique plutôt qu'un simple booléen de tableau de bord.

## Dynamique de valve

```text
d(valvePosition)/dt = (valveCommand - valvePosition) / τvalve
```

Une panne de valve bloquée fige volontairement l'état de l'actionneur. Aucune panne aléatoire n'est générée.

## Relation de débit

Le modèle calcule la hauteur de pompe disponible à partir de la vitesse de pompe et de la différence de niveau de liquide. Le débit agrégé dépend ensuite de :

```text
nominal pump-bank capacity
× valve opening
× available-head factor
```

Le modèle produit donc un comportement causal :

```text
valve closed        → no transfer
pump stopped        → no transfer
power removed       → pump decelerates → flow decays
source level falls  → hydraulic conditions change
```

## Dynamique de mesure

Le signal de débit mesuré est un état séparé avec une réponse du premier ordre :

```text
d(flowMeasured)/dt = (biasedActualFlow - flowMeasured) / τsensor
```

Cela permet au cours de distinguer :

```text
actual process value
vs
measured / reported value
```

Un exercice de biais de capteur ne modifie que le chemin de mesure ; il ne change pas magiquement le vrai débit de processus.

## Équilibre de citerne

Pour les citernes agrégées source et réceptrice :

```text
d(levelSource)/dt      = -flow / areaSource
d(levelDestination)/dt =  flow / areaDestination
```

Le modèle conserve donc le volume de liquide transféré dans sa géométrie simplifiée.

## Pression

La pression hydrostatique pédagogique est :

```text
p = ρgh
```

C'est utile pour comprendre la causalité mesure/commande, mais ce n'est pas un modèle de pression de confinement LNG.

## Demande électrique de pompe

Le modèle déduit la charge approximative de la pompe de la puissance hydraulique :

```text
P ≈ ρ g Q H / η
```

Ce `pumpPowerKW` calculé devient une **entrée réelle du modèle de PMS via le Vessel Coordinator**.

Ainsi la chaîne intégrée est :

```text
Cargo equations
→ pumpPowerKW
→ PMS external Cargo load
→ bus/load-shed state
→ Cargo powerAvailable
→ Cargo equations
```

## Vérifier le modèle avant le PLC

Exécute :

```bash
./labctl build
./labctl demo cargo
```

Pendant la démo, vérifie la séquence plutôt que de seulement regarder les nombres bouger :

1. la commande de valve change,
2. la position de valve évolue dans le temps,
3. le retour de valve devient vrai,
4. la commande de pompe change,
5. la vitesse de pompe monte dans le temps,
6. le débit mesuré monte après que le processus répond,
7. le niveau source baisse,
8. le niveau destination monte,
9. la demande électrique de la pompe monte.

Capture Modbus dans un autre terminal :

```bash
./labctl capture cargo modbus
```

Prouve ensuite une valeur de bout en bout avec `docs/08-reference/generated-io-map.md`.

## Limites explicites

Ce modèle ne revendique pas de fidélité pour :

- la thermodynamique cryogénique,
- le transfert de chaleur de la membrane de citerne,
- la génération/réliquéfaction de BOG,
- les vraies courbes de pompe/NPSH/cavitation,
- le coup de bélier/le water hammer,
- l'hydraulique des bras de chargement de terminal,
- le minutage ESD approuvé par la classification.

Ces limites font partie de la leçon, pas cachées derrière l'interface.
