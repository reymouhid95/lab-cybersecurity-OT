# Construction du PLC

OpenPLC Runtime est utilisé parce qu'il exécute des programmes IEC 61131-3 et fournit les options d'intégration Modbus et OPC UA actuelles.

Runtime officiel :
https://github.com/Autonomy-Logic/openplc-runtime

## Projet PLC

La source Structured Text est :

```text
openplc/cargo/CargoControl.st
```

## Mapping E/S

Mapping recommandé :

| Symbole PLC | Fonction | E/S virtuelles |
|---|---|---|
| `DI_ValveOpenFB` | retour de vanne | entrée discrète 0 |
| `DI_PumpRunFB` | retour de pompe | entrée discrète 1 |
| `AI_LevelSource` | niveau source | registre d'entrée 0 |
| `AI_LevelDestination` | niveau de destination | registre d'entrée 1 |
| `AI_Flow` | débit | registre d'entrée 2 |
| `AI_Pressure` | pression | registre d'entrée 3 |
| `DO_Pump` | commande de pompe | bobine 0 |
| `DO_Valve` | commande de vanne | bobine 1 |

## Logique

Le programme PLC :

- vérifie le mode de transfert,
- vérifie l'état de sécurité,
- ouvre la vanne,
- démarre la pompe seulement après le retour de vanne,
- identifie un écart commande/retour,
- expose les variables de processus pour OPC UA.

## OpenPLC Editor

OpenPLC Runtime v4 actuel utilise la configuration de projet générée par l'Editor pour des fonctionnalités comme les E/S Modbus distants et OPC UA.

Ne modifie pas manuellement la configuration des plugins du runtime en pensant qu'elle restera persistante après le déploiement d'un nouveau projet d'Editor.
