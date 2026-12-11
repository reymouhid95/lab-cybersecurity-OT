# Mise en service du historian

Le dépôt ne livre **aucun NodeId d'entrée OPC UA deviné** dans la configuration active de Telegraf.

La procédure correcte est la suivante :

```text
OpenPLC deployment
→ live OPC UA discovery
→ binding-plan resolution
→ install verified Telegraf fragment
→ restart Telegraf
→ verify InfluxDB
```

## 1 — Découvrir le serveur en fonctionnement

```bash
./labctl opcua cargo
```

## 2 — Résoudre les balises pédagogiques

```bash
./labctl bind-plan cargo
```

Le plan de liaison applique le principe de fermeture sur échec si les balises requises sont manquantes ou ambiguës.

## 3 — Installer le fragment d'entrée vérifié

```bash
./labctl hist-install cargo
```

La commande copie :

```text
evidence/opcua/cargo-telegraf-fragment.conf
```

vers :

```text
historian/generated/cargo.conf
```

puis redémarre Telegraf.

Répéter l'opération pour `pms` et `propulsion`.

## 4 — Vérifier l'échantillon

Comparer la même valeur dans :

```text
OpenPLC online state
OPC UA discovery/client
InfluxDB
Grafana
```

## Comportement en cas de défaillance

Si un endpoint OPC UA est indisponible, le historian ne reçoit plus d'échantillon en provenance de cette entrée (`receives no new samples`). La pile ne doit jamais fabriquer de valeurs de processus de substitution.

## Points de terminaison internes au réseau d'exploitation

```text
Cargo      opc.tcp://openplc-cargo:4840/openplc/opcua
PMS        opc.tcp://openplc-pms:4840/openplc/opcua
Propulsion opc.tcp://openplc-propulsion:4840/openplc/opcua
```
