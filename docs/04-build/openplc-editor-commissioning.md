# Mise en service avec OpenPLC Editor

OpenPLC Runtime est sans interface graphique (headless) et OpenPLC Editor est la station d'ingénierie utilisée pour créer, cartographier et déployer les projets de contrôleur.

Les notes de dépendances actuelles sont conservées dans `DEPENDENCIES.md`.

## Correspondance source de vérité

Avant de créer les groupes d'E/S, garde ces deux fichiers ouverts :

```text
docs/08-reference/generated-io-map.md
openplc/mapping_contract.json
```

La carte générée donne la variable de processus, l'objet/l'adresse/l'échelle Modbus et le symbole PLC correspondant. Le contrat de cartographie est vérifié par machine afin qu'un point d'E/S ordinaire ne puisse pas exister silencieusement dans le modèle de processus sans un symbole PLC documenté.

## Runtime Cargo

Démarrage :

```bash
docker compose up -d openplc-cargo cargo-io cargo-plant
```

Cible de l'Editor :

```text
https://127.0.0.1:8443
```

E/S distantes :

```text
Host: cargo-io
Port: 5020
Unit ID: 1
```

### Groupes d'E/S Cargo

| Zone | Adresse | Représentation brute | Signification | Direction |
|---|---:|---|---|---|
| Coil | 0 | BOOL | commande du parc de pompes Cargo | PLC → I/O |
| Holding | 0 | 0–1000 | commande de valve en millièmes | PLC → I/O |
| Discrete | 0 | BOOL | retour valve ouverte | I/O → PLC |
| Discrete | 1 | BOOL | retour pompe en marche | I/O → PLC |
| Discrete | 2 | BOOL | destination high-high | I/O → PLC |
| Discrete | 3 | BOOL | source low-low | I/O → PLC |
| Input Reg | 0 | mm | niveau source | I/O → PLC |
| Input Reg | 1 | mm | niveau destination | I/O → PLC |
| Input Reg | 2 | m³/h | débit Cargo mesuré | I/O → PLC |
| Input Reg | 3 | kPa ×10 | pression hydrostatique source | I/O → PLC |
| Input Reg | 4 | 0–1000 | position réelle de valve | I/O → PLC |
| Input Reg | 5 | 0–1000 | vitesse réelle du parc de pompes | I/O → PLC |
| Input Reg | 6 | kW | charge électrique calculée du parc de pompes | I/O → PLC |

Les adresses 20+ sont des canaux de panne d'instructeur et ne doivent pas être exposés comme commandes ordinaires d'opérateur.

## Runtime Power Management

Cible de l'Editor :

```text
https://127.0.0.1:8444
```

E/S distantes :

```text
Host: pms-io
Port: 5021
Unit ID: 1
```

Correspondance principale :

- Coils 0–3 : commandes de démarrage/disjoncteur des générateurs
- Coils 4–5 : commandes de délestage
- Holding 0–2 : indicateurs de demande de charge d'entraînement autonome
- Input 0 : fréquence ×100
- Input 1 : tension p.u. ×1000
- Input 2–5 : puissance, charge et réserve des générateurs en kW
- Input 6–7 : vitesse du générateur p.u. ×1000
- Input 8 : charge électrique couplée Cargo en kW
- Input 9 : charge auxiliaire de propulsion couplée en kW
- Discrete 0–8 : disponibilité, disjoncteurs, sous-fréquence, blackout, permissions de synchronisation et état du bus

Les entrées kW inter-systèmes sont écrites dans le **modèle de processus** du PMS par le Vessel Coordinator. Ce ne sont pas des valeurs de tableau de bord d'instructeur.

## Runtime Propulsion

Cible de l'Editor :

```text
https://127.0.0.1:8445
```

E/S distantes :

```text
Host: propulsion-io
Port: 5022
Unit ID: 1
```

Correspondance principale :

- Coil 0 : commande de pré-lubrification
- Coil 1 : autorisation moteur
- Holding 0 : commande de carburant en millièmes
- Holding 1 : commande de pas d'hélice en millièmes
- Input 0 : RPM ×10
- Input 1 : pression de lubrification bar ×100
- Input 2 : coolant °C ×10
- Input 3 : vitesse du navire kn ×100
- Input 4 : charge du moteur % ×10
- Input 5 : couple de l'hélice, 10 N·m par compte
- Input 6 : charge auxiliaire électrique kW
- Discrete 0–3 : marche / lubrification basse / coolant élevé / survitesse

## OPC UA

Pour chaque projet PLC :

1. ajoute un serveur OPC UA dans l'Editor,
2. choisis les réglages d'endpoint / de namespace,
3. sélectionne les variables requises par l'HMI et le historian,
4. choisis et documente la policy/mode de sécurité,
5. déploie,
6. parcours l'espace d'adresses avec un client OPC UA,
7. enregistre les NodeId exacts, les types de données, la Quality et le comportement d'horodatage,
8. configure seulement ensuite FUXA et Telegraf.

Ne traite pas les NodeId d'exemple du dépôt comme une vérité mise en service.

## Test de panne

Arrête un contrôleur alors que le modèle de processus continue de tourner.

Attendu :

- l'interrogation contrôleur → E/S s'arrête,
- la fraîcheur OPC UA s'arrête,
- l'état sous-jacent du modèle de processus reste observable à travers le Learning Portal,
- la logique d'alarme sur données périmées s'active après son délai configuré,
- l'apprenant peut distinguer **la panne de contrôleur**, **la panne de processus** et **la panne de visibilité**.
