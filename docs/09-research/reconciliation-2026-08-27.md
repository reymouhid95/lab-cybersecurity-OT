# Réconciliation canonique — 27 août 2026

## Pourquoi cette passe était nécessaire

Le handoff canonique Notion décrivait un état post-audit plus récent que la release
packagée la plus récente. Le package passait encore ses propres gates, mais ces
gates annonçaient 46 tests et plusieurs commandes de preuve d'exécution documentées
étaient absentes de `labctl`. Cela signifiait que le dépôt, le manifeste de release
et Notion n'étaient pas encore un seul état reproductible.

## Dérives détectées et réparées

- Contrat statique documenté des **49 tests** rétabli en ajoutant trois tests de
  contrat de preuve d'exécution et en exécutant les 49 tests.
- Ajout de `./labctl observe` avec une provenance de timestamp explicite : l'état
  processus/navire utilise l'heure de réception de l'observateur tout en
  préservant les horloges source ; les transitions d'alarme préservent le
  timestamp source du moteur d'alarme.
- Ajout de `./labctl conduit-check` face à `security/conduits.json`.
- L'analyse résiduelle du processus Cargo accepte désormais aussi le JSONL de
  l'observateur en plus du CSV.
- Ajout de `./labctl hist-fresh` avec sortie de preuve et chargement du `.env`
  du projet.
- Ajout de `./labctl opcua-outage <domain> start|restore`, qui n'isole que le
  réseau d'exploitation OpenPLC et refuse de continuer si le conduit de commande
  fixe est déjà absent.
- Ajout de `timestamp = "source"` aux liaisons Telegraf OPC UA générées afin que
  les données du historian mis en service préservent les timestamps source OPC UA.
- Identités de conduit Modbus documentées corrigées vers Cargo
  `172.28.20.10 → 172.28.20.20`, PMS `172.28.40.10 → 172.28.40.20`,
  Propulsion `172.28.60.10 → 172.28.60.20`.
- Identifiant de l'expérience de flux bloqué corrigé en
  `EXP-CARGO-BLOCKED-FLOW`.
- InfluxDB OSS mis à jour de 2.7.12 vers 2.9.1 (revu) après vérification de la
  release/Docker en amont ; l'implication de la migration de hachage de jeton de
  2.9 a été documentée.

## Validations exécutées après réparation

```text
pytest                         49 passed
plant ↔ I/O traceability      PASS
generated I/O drift check     PASS
quality gate                   PASS
deep review                    PASS
research/publication gate      PASS
pedagogy gate                  PASS
release gate                   PASS
```

## Limite du runtime

Cette réconciliation **ne** revendique **pas** la mise en service runtime
Docker/OpenPLC/OPC UA/FUXA/Influx. Les Gates A–G de
`docs/04-build/server-acceptance-test.md` exigent toujours un serveur cible
capable de Docker et des preuves d'exécution conservées.

## Prochaine limite de décision

La décision de design sur la fidélité réseau est désormais complète mais reste non
validée en runtime. La prochaine étape réseau n'est **pas** une construction de
topologie complète : après le passage des Gates A–G canoniques sur le serveur
cible, exécuter une tranche verticale minimale Containerlab + routage Linux +
nftables et collecter les preuves NF-A–NF-G avant d'étendre le routage vers la
DMZ/fournisseur/OT complet.

## Point d'étape de durcissement à 61 tests

Après la réconciliation à 49 tests, l'audit récursif a trouvé trois lacunes de
qualité publication/runtime : l'évaluation des preuves pouvait être satisfaite par
des booléens de métadonnées, les secrets disposaient de substituts exécutables de
repli, et la sauvegarde manquait d'un contrat de restauration protégé. Ce point
d'étape a ajouté la vérification SHA-256 des artefacts et des contrôles
sémantiques d'expérience, un traitement des secrets en mode fail-closed, une
sauvegarde à froid/restauration protégée, des niveaux de disponibilité explicites,
un profilage de ressources fondé sur les preuves, et des contrôles de chaîne
d'approvisionnement GitHub. Cette suite statique a collecté et fait passer
**61 tests** ; l'acceptation runtime Docker restait en attente du serveur cible.


## Point d'étape de sémantique d'expérience à 68 tests

Une passe supplémentaire en Critic Mode a montré que des preuves de forme valide
pouvaient encore surestimer la preuve causale pour plusieurs expériences. L'évaluateur
est donc passé au schéma v3 et chacune des sept expériences dispose désormais d'une
branche sémantique explicite plus une comptabilité complète des métriques. Une
métrique déclarée n'est émise que sous forme `measured` avec sémantique
source/unité/timestamp, ou sous forme `unavailable` avec une raison explicite ;
l'évaluateur n'invente pas de valeurs.

Les contrats renforcés exigent que l'exécution de déclenchement du générateur PMS
conserve la chronologie d'état du PMS et prouve le déclenchement ordonné, la perte
de disjoncteur, la dérive de fréquence/blackout, la conséquence sur le navire et la
chronologie des alarmes PMS. L'exécution de panne de refroidissement de propulsion
doit prouver `faultCoolingFail`, `highCoolantTemp`, puis l'inhibition de protection
`engineEnable=false` visible par le PLC plus tard, avec l'alarme de haute température
du liquide de refroidissement. L'interruption OPC UA Cargo exige désormais une
exécution avec un `opcua-outage.json` bornée à l'exécution, une capture Modbus Cargo
chronométrée déterministe, le `modbus.log` de Zeek, et une transaction Modbus dont
le timestamp tombe dans la fenêtre d'interruption supervisée vérifiée.

La suite statique collecte désormais **68 tests**. La mise en service runtime n'est
toujours pas revendiquée : Docker/OpenPLC/OPC UA/FUXA/Influx et les Gates A–G de
fidélité réseau restent en attente d'exécution sur le serveur cible avec preuves
conservées.
