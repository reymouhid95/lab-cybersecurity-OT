# Registre de provenance des données

Chaque valeur visible par l'utilisateur doit avoir une source documentée.

## Cargo

| Tag | Source | I/O | PLC / usage | En aval |
|---|---|---|---|---|
| Niveau source | état de cuve Modelica | IR0, mm | contexte transfert/sécurité | OPC UA / HMI / historian |
| Niveau destination | état de cuve Modelica | IR1, mm | contexte high-high | OPC UA / HMI / historian |
| Débit mesuré | débit hydraulique Modelica + retard/biais du transmetteur | IR2, m³/h | vérification sans débit | OPC UA / HMI / historian |
| Pression source | calcul pédagogique `ρgh` | IR3, kPa×10 | contexte processus | OPC UA |
| Puissance pompe | estimation de la puissance hydraulique | IR6, kW | contexte énergie | Vessel Coordinator / PMS |
| Retour pompe | seuil de vitesse dynamique de la pompe | DI1 | logique désaccord/sans débit | OPC UA / alarmes |
| Retour vanne | seuil de position de vanne dynamique | DI0 | permissive pompe | OPC UA / alarmes |

## Power Management

| Tag | Source | I/O | PLC / usage | En aval |
|---|---|---|---|---|
| Fréquence | équation dynamique du bus PMS | IR0, Hz×100 | sous-fréquence / délestage | OPC UA / HMI / alarmes |
| Charge totale | somme des composants de charge actifs | IR4, kW | contexte opérateur | OPC UA / historian |
| Réserve | capacité en ligne − charge | IR5, kW | décision de démarrage Gen 2 | OPC UA / HMI / alarme |
| Charge Cargo | Cargo pumpPowerKW via coordinator | IR8, kW | visibilité de dépendance | HMI / historian |
| Charge auxiliaire | sortie auxiliaire de propulsion via coordinator | IR9, kW | visibilité de dépendance | HMI / historian |
| Retour disjoncteur | état générateur/disjoncteur du PMS | DI2/DI3 | séquencement | HMI / contexte d'alarme |

## Propulsion

| Tag | Source | I/O | PLC / usage | En aval |
|---|---|---|---|---|
| Régime moteur | équation dynamique de l'arbre | IR0, RPM×10 | contrôle/trip de vitesse | OPC UA / HMI |
| Pression de lubrification | équation d'état du système de lubrification | IR1, bar×100 | permissive de démarrage / trip | OPC UA / alarme |
| Température de refroidissement | équation d'état thermique | IR2, °C×10 | alarme machine | OPC UA / alarme |
| Couple de l'hélice | relation charge vitesse/lame | IR5, 10 N·m/count | contexte de charge | OPC UA |
| Charge électrique auxiliaire | état de fonctionnement de la machine | IR6, kW | Vessel Coordinator → PMS | HMI / historian |

## Provenance inter-systèmes

La chaîne intégrée importante est :

```text
Cargo pump dynamics
→ pumpPowerKW
→ Vessel Coordinator
→ PMS externalCargoLoadKW
→ frequency / reserve / bus state
→ Vessel Coordinator
→ Cargo powerAvailable
→ Cargo pump dynamics
```

Cela referme une boucle causale réelle entre deux modèles de processus logiciels.

Le registre de provenance existe pour empêcher le HMI/historian de dériver du modèle d'ingénierie.
