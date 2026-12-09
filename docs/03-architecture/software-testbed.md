# Banc d'essai défini par logiciel

Le matériel étant optionnel, l'environnement exécutable utilise une approche logicielle haute fidélité.

## Couche 1 — Physique du processus

OpenModelica compile un modèle dynamique de transfert Cargo vers une FMU de co-simulation FMI.

Le modèle calcule :

- le niveau de cuve source,
- le niveau de cuve destination,
- le débit,
- la pression hydrostatique,
- l'effet vanne/pompe.

## Couche 2 — Périphérique I/O

Un service Modbus TCP représente une station I/O distante.

Il expose :

- les mesures de processus sous forme de registres d'entrée,
- les retours d'équipement sous forme d'entrées discrètes,
- les commandes pompe/vanne sous forme de bobines.

Les valeurs proviennent du modèle de processus.

## Couche 3 — PLC

OpenPLC Runtime exécute la logique de contrôle IEC 61131-3.

## Couche 4 — Intégration de l'information

Le serveur OPC UA d'OpenPLC expose les variables processus/contrôleur.

## Couche 5 — Historian

Telegraf lit OPC UA et écrit dans InfluxDB.

## Couche 6 — Visualisation

Grafana affiche les tendances actuelles et historiques.

## Couche 7 — Preuves de sécurité

La capture de paquets est réalisée sur les conduits contrôleur/I/O et OPC-UA.

## Provenance des données

Chaque valeur devrait avoir une entrée dans `docs/08-reference/data-provenance.md`.
