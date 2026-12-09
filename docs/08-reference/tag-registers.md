# Référence des tags et registres

Cette page est le contrat I/O inter-couches pour le lab logiciel exécutable.

Une adresse Modbus n'a pas de sens par elle-même. Le sens vient de ce contrat documenté.

## Cargo

### Commandes

| Objet Modbus | Adresse | Sens | Brut → modèle |
|---|---:|---|---|
| Coil | 0 | commande de la banque de pompes Cargo | `0/1 → false/true` |
| Holding Register | 0 | commande agrégée de vanne de transfert | `0…1000 → 0.0…1.0` |
| Coil | 20 | défaut de panne de pompe de l'instructeur | Boolean |
| Coil | 21 | défaut de vanne bloquée de l'instructeur | Boolean |
| Holding Register | 20 | biais positif du capteur de débit de l'instructeur | `raw × 0.1 %` |

`powerAvailable` n'est pas un point d'opérateur Modbus normal. Dans le profil de navire intégré, il est fourni directement par le Vessel Coordinator à partir de l'état bus/délestage du PMS.

### Mesures et retours

| Objet | Adresse | Sens | Représentation brute |
|---|---:|---|---|
| Input Register | 0 | niveau agrégé de la cuve source | mm |
| Input Register | 1 | niveau agrégé de destination | mm |
| Input Register | 2 | débit Cargo mesuré | m³/h |
| Input Register | 3 | pression hydrostatique source | kPa × 10 |
| Input Register | 4 | position de vanne | fraction × 1000 |
| Input Register | 5 | vitesse de la banque de pompes | fraction × 1000 |
| Input Register | 6 | demande électrique calculée de la banque de pompes | kW |
| Discrete Input | 0 | retour vanne ouverte | Boolean |
| Discrete Input | 1 | retour pompe en marche | Boolean |
| Discrete Input | 2 | high-high de destination | Boolean |
| Discrete Input | 3 | low-low de source | Boolean |

## Power Management

### Commandes et demandes de charge autonomes

| Objet | Adresse | Sens |
|---|---:|---|
| Coil | 0 | démarrage du générateur 1 |
| Coil | 1 | démarrage du générateur 2 |
| Coil | 2 | commande du disjoncteur du générateur 1 |
| Coil | 3 | commande du disjoncteur du générateur 2 |
| Coil | 4 | délestage de charge pédagogique hôtel/auxiliaire |
| Coil | 5 | délestage de la charge électrique Cargo |
| Coil | 20 | trip Gen 1 de l'instructeur |
| Coil | 21 | trip Gen 2 de l'instructeur |
| Holding Register | 0 | demande de charge hôtel autonome (`0/1`) |
| Holding Register | 1 | demande de charge Cargo autonome (`0/1`) |
| Holding Register | 2 | demande d'exercice de propulsion électrique optionnelle (`0/1`) |

Le Vessel Coordinator intégré fournit aussi les valeurs réelles `externalCargoLoadKW` et `externalAuxLoadKW` directement au modèle de processus PMS. Ces valeurs proviennent des modèles de processus Cargo et propulsion plutôt que de registres arbitraires.

### Mesures et retours

| Objet | Adresse | Sens | Représentation brute |
|---|---:|---|---|
| Input Register | 0 | fréquence du bus | Hz × 100 |
| Input Register | 1 | tension du bus | p.u. × 1000 |
| Input Register | 2 | puissance active Gen 1 | kW |
| Input Register | 3 | puissance active Gen 2 | kW |
| Input Register | 4 | charge électrique totale | kW |
| Input Register | 5 | réserve tournante | kW |
| Input Register | 6 | vitesse Gen 1 | p.u. × 1000 |
| Input Register | 7 | vitesse Gen 2 | p.u. × 1000 |
| Input Register | 8 | contribution réelle de la charge Cargo | kW |
| Input Register | 9 | contribution réelle de la charge auxiliaire de propulsion | kW |
| Discrete Input | 0 | Gen 1 prêt |
| Discrete Input | 1 | Gen 2 prêt |
| Discrete Input | 2 | retour du disjoncteur Gen 1 |
| Discrete Input | 3 | retour du disjoncteur Gen 2 |
| Discrete Input | 4 | sous-fréquence |
| Discrete Input | 5 | blackout |
| Discrete Input | 6 | permissive de synchronisation Gen 1 |
| Discrete Input | 7 | permissive de synchronisation Gen 2 |
| Discrete Input | 8 | bus sous tension |

## Propulsion et machines

### Commandes

| Objet | Adresse | Sens | Représentation brute |
|---|---:|---|---|
| Coil | 0 | commande de pré-lubrification | Boolean |
| Coil | 1 | activation du moteur | Boolean |
| Coil | 20 | panne de pompe de lubrification de l'instructeur | Boolean |
| Holding Register | 0 | commande de carburant | `0…1000 → 0.0…1.0` |
| Holding Register | 1 | commande de pas de l'hélice | `0…1000 → 0.0…1.0` |

`auxPowerAvailable` est fourni par le Vessel Coordinator dans le profil intégré. Il contrôle le chemin de pré-lubrification qui dépend électriquement de l'alimentation ; une fois le moteur en rotation, le modèle pédagogique représente la contribution de la pompe de lubrification principale entraînée par le moteur.

### Mesures et retours

| Objet | Adresse | Sens | Représentation brute |
|---|---:|---|---|
| Input Register | 0 | vitesse du moteur | RPM × 10 |
| Input Register | 1 | pression d'huile de lubrification | bar × 100 |
| Input Register | 2 | température du fluide de refroidissement | °C × 10 |
| Input Register | 3 | réponse de vitesse du navire | kn × 100 |
| Input Register | 4 | charge du moteur | % × 10 |
| Input Register | 5 | couple de charge de l'hélice | 10 N·m per count |
| Input Register | 6 | charge électrique auxiliaire de propulsion | kW |
| Discrete Input | 0 | moteur en marche |
| Discrete Input | 1 | pression de lubrification basse |
| Discrete Input | 2 | température de refroidissement élevée |
| Discrete Input | 3 | survitesse |

## Règle de gestion des changements

Lorsque tu ajoutes ou modifies un tag, mets à jour chaque couche affectée :

```text
Modelica variable
→ FMU contract
→ I/O configuration
→ Modbus map
→ PLC symbol
→ OPC UA node
→ HMI / alarm
→ historian
→ walkthrough
→ detection / evidence logic
```

Une exécution `pytest` réussie vérifie automatiquement plusieurs de ces correspondances.
