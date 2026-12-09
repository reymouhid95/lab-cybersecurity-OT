# Parcours de démarrage

Ce dépôt contient deux parcours. Commence par celui qui correspond à
l'environnement que tu peux réellement lancer aujourd'hui.

## Parcours 1 — Lab OT M2 (le contenu de `docker-compose.yml`)

Un lab sans matériel : une usine générique en cinq conteneurs Docker — OpenPLC
(Modbus TCP), un serveur OPC UA, un courtier Mosquitto, Zeek et une HMI. Aucun
processus physique n'est simulé : chaque valeur doit donc avoir une origine
définie.

Ta première session suit une seule route :

1. Lis [README.md](README.md) pour la carte des conteneurs, les trois tags et
   les quatre exercices.
2. Lance `./scripts/start.sh`, puis `./scripts/status.sh` et
   `./scripts/test.sh`.
3. Ouvre **http://127.0.0.1:8090** et vérifie que `tank_level`, `flow_rate` et
   `pump_state` évoluent.
4. Traite les exercices du README : référence normale, comparaison des
   protocoles, détection d'anomalies dans les logs Zeek, architecture
   sécurisée.

Ne commence pas par les captures de paquets. Commence par comprendre ce que le
processus est censé faire.

### Qu'est-ce qui compte comme donnée valide ?

Chaque valeur doit avoir une provenance définie. Par exemple :

```text
usine/tank_level
→ registre Modbus 40001 écrit par le simulateur openplc
→ nœud OPC UA Usine/tank_level lu depuis Modbus
→ topic MQTT usine/tank_level publié chaque seconde
→ entrée Zeek conn.log / modbus.log / mqtt.log
→ tuile de la HMI
```

Rien ne doit apparaître sur la HMI parce que c'est « réaliste ». Si la chaîne
casse à un maillon, cette rupture est en elle-même l'observation à expliquer.

### Question centrale

> Quand un opérateur voit un paquet ou une alarme, peut-il remonter jusqu'à la
> valeur de processus qu'il représente — et distinguer une attaque d'une panne ?

Une réponse valide sépare trois choses : ce que les journaux prouvent, ce que
tu en déduis, et ce qu'il te reste à mesurer.

### Critère de réussite

Tu dois pouvoir expliquer la route ci-dessus à un autre ingénieur **sans
relire cette page**.

## Parcours 2 — LNG Carrier Virtual Engineering Lab (les chapitres de `docs/`)

Le cours traite le scénario étendu : déchargement Cargo, gestion électrique,
propulsion, alarmes, historian et preuve par paquets, avec la question « une
pompe tourne, le débit Cargo a disparé — pourquoi ? ».

Cette pile est un autre ensemble de services. Elle est décrite dans
`docker-compose.original.yml` et `compose.production.yml`, et elle **n'est pas**
démarrée par `./scripts/start.sh` ; les commandes `./labctl build` et
`./labctl up` la visent et attendent que ces services navire soient présents
dans `docker-compose.yml`.

Pour y travailler, lis d'abord [la page d'accueil du cours](docs/index.md),
puis le [guide visuel du processus](docs/00-learning/visual-guide.md) et le
[premier lancement sûr](docs/04-build/first-run.md).

## Après le parcours 1

1. Établis une référence normale et explique chaque observation qui la
   compose.
2. Compare Modbus, OPC UA et MQTT comme preuves, pas comme arguments
   commerciaux.
3. Construis une règle de détection à partir des logs Zeek, avec un seuil et
   ses faux positifs connus.
4. Redessine l'architecture et justifie chaque contrôle que tu ajoutes.

La compétence visée n'est pas « Docker a démarré ». C'est la capacité
d'expliquer une transition d'état, de la valeur de processus au paquet jusqu'à
ses conséquences pour l'opérateur.

## Documents associés

- [ARCHITECTURE.md](ARCHITECTURE.md) — carte des conteneurs et du réseau du
  parcours 1
- [TROUBLESHOOTING.md](TROUBLESHOOTING.md) — dépannage
- [SECURITY.md](SECURITY.md) — limites et restrictions du lab
