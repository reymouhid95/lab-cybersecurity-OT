# Registre d'atteignabilité de la panne de refroidissement de propulsion

## Décision

L'expérience enregistrée `EXP-PROP-COOLING-FAULT` doit être physiquement atteignable
dans le modèle pédagogique exécutable. Une alarme déclarée ou une branche
d'évaluateur ne suffit pas.

Le gain de panne de refroidissement antérieur était de `0.90 °C/% load`. À plein
carburant et plein pas, l'équation d'arbre en régime permanent du modèle se
stabilise autour de `58.5%` de charge. Sa cible de liquide de refroidissement
dégradée n'était donc que d'environ `87.7 °C`, sous le déclenchement à `92 °C`.
L'expérience ne pouvait pas atteindre sa propre condition de protection lors d'une
exploitation prolongée.

Le gain pédagogique corrigé est de `1.20 °C/% load`. Avec la même charge
permanente exécutable :

```text
healthy target  = 35 + 0.48 × 58.5 ≈ 63.1 °C
impaired target = 35 + 1.20 × 58.5 ≈ 105.2 °C
trip threshold  = 92 °C
```

L'exploitation maximale saine reste sous le seuil, tandis que la dégradation
déterministe du refroidissement le franchit désormais avec marge.
`tests/test_model_sanity.py` dérive l'équilibre à partir des paramètres réels de
couple, de traînée et de vitesse et échoue si une modification ultérieure d'un
paramètre casse l'une ou l'autre limite.

## Exercice reproductible avant PLC

Lance une capture de paquets et le scénario contrôlé dans des terminaux séparés :

```bash
./labctl capture propulsion modbus
./labctl demo propulsion-cooling
```

Le scénario :

1. efface les deux pannes d'instructeur de propulsion ;
2. établit le pré-lubrification et la charge pédagogique maximale prolongée ;
3. vérifie que `highCoolantTemp` est faux avant l'intervention ;
4. asserte `faultCoolingFail` sur la bobine Modbus 21 ;
5. enregistre la chronologie de température et d'états discrets ;
6. sort avec un code non nul sauf si l'entrée haute température devient vraie ;
7. efface la panne et passe des commandes, même après un échec.

La chronologie est enregistrée dans
`evidence/live/propulsion/pre-plc-cooling-timeline.jsonl`. Elle est explicitement
libellée `pre_plc_commissioning_not_experiment_evidence` afin de ne pas être confondue
avec une exécution de recherche acceptée.

## Limite des preuves

`./labctl demo` contourne délibérément OpenPLC. Elle prouve l'usine, les E/S Modbus,
l'intervention de panne et l'atteignabilité de l'entrée d'alarme. Elle ne prouve
**pas** l'action finale du contrôleur.

Une exécution `EXP-PROP-COOLING-FAULT` acceptée exige encore que le PLC mis en
service possède `engineEnable` et doit conserver la séquence ordonnée :

```text
faultCoolingFail
→ coolantTempC rises
→ highCoolantTemp true
→ later engineEnable false
```

L'évaluateur d'expérience, le PCAP, la chronologie d'état de propulsion normalisée
et la chronologie d'alarme restent autoritaires pour cette revendication.

## Limite du modèle

Le gain est une calibration pédagogique transparente de faible ordre. Il n'est pas
ajusté à un moteur MAN, WinGD ou Wärtsilä spécifique et ne valide ni la masse
thermique réelle du système de refroidissement, ni les points de consigne de
déclenchement, ni le chronométrage de l'arrêt. Des répétitions sur le serveur cible
sont encore requises avant de rapporter une latence ou une variance mesurées.
