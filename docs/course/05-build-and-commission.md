# 05 — Mettre le lab en service comme un ingénieur

## Pourquoi c'est important

Démarrer des conteneurs, c'est du déploiement. La **mise en service** prouve que les interfaces signifient bien ce que tu crois qu'elles signifient.

## Visite visuelle — objet de test et simulateur

Utilise la figure 9 de Lee (2024), le banc de test intégré LNGC PMS-HIL : https://www.mdpi.com/2077-1312/12/7/1236

**Remarque :** le PMS/MSBD cible et le côté simulation/commande sont distincts. Cette séparation est la mentalité que tu conserves dans le logiciel.

## Accroche mémoire

```text
MODEL FIRST → I/O SECOND → PLC THIRD → SUPERVISION FOURTH
```

Ne débogue pas les quatre en même temps.

## Action de laboratoire — mise en service par étapes

Nouveau dans le dépôt ? Termine d'abord le [premier lancement sûr](../04-build/first-run.md).
Il couvre le clonage, les prérequis, les identifiants, les pages attendues et le dépannage.
Pour une session d'apprentissage guidée, utilise la [première investigation Cargo](../06-scenarios/first-cargo-investigation.md).
Pour l'acceptation conservée, l'orchestrateur ci-dessous exécute déjà les étapes build/demo ;
les phases suivantes expliquent ces couches plutôt que d'exiger un second run.

### Phase 1 — serveur

```bash
./labctl commission start
```

Cela fige la provenance du code source, conserve les journaux et exécute le serveur ainsi que les jalons pré-PLC en un seul run d'acceptation reprenable.

### Phase 2 — prouver le modèle + I/O avant le PLC

```bash
./labctl build
./labctl demo pms
./labctl demo cargo
./labctl demo propulsion
```

Ces démonstrations de mise en service pilotent volontairement l'I/O côté logiciel. Elles répondent à la question : *le processus + I/O + Modbus fonctionnent-ils avant l'introduction de la logique PLC ?*

Prouve ensuite que l'alarme de refroidissement de la propulsion est physiquement atteignable plutôt que simplement déclarée dans le code :

```bash
./labctl demo propulsion-cooling
```

La commande échoue si le seuil de température déterministe n'est pas atteint et enregistre une chronologie nommée pré-PLC. Elle ne revendique pas l'arrêt de protection du PLC, car cela requiert l'expérience mise en service prévue plus tard.

### Phase 3 — mettre OpenPLC en service

Pour chaque domaine :

1. importer/utiliser le Structured Text,
2. configurer le point de terminaison Modbus documenté pour l'I/O distant,
3. faire correspondre les symboles au contrat registre/données,
4. déployer sur le bon runtime,
5. vérifier les valeurs en ligne.

### Phase 4 — jalon de binding OPC UA

```bash
./labctl commission resume evidence/commissioning/<run>
```

Une fois les preuves PLC en direct requises enregistrées, `resume` effectue une découverte, un binding et des vérifications de fraîcheur du historian, tous limités au run, pour les trois domaines. On n'autorise pas le historian à faire confiance à des NodeIds devinés.

### Phase 5 — HMI

```bash
./labctl fuxa bootstrap
# bind verified OPC UA tags
./labctl fuxa export
./labctl fuxa validate
```

### Phase 6 — daemon

```bash
sudo ./deploy/install-systemd.sh
systemctl status lng-ot-lab
```

Conserve les preuves de redémarrage, de restauration et de ressources, puis exige :

```bash
./labctl commission finalize evidence/commissioning/<run>
```

## Ce que tu dois voir

Si une couche échoue, arrête-toi et corrige-la. Ne masque pas la lacune avec des données de substitution.

## Explique-le en 60 secondes

Pourquoi la mise en service pré-PLC est-elle utile, et pourquoi ne prouve-t-elle **pas encore** la boucle de contrôle finale ?

## Aller plus loin

- [Parcours complet](../04-build/software-lab-walkthrough.md)
- [Orchestrateur de mise en service](../04-build/commissioning-orchestrator.md)
- [Mise en service d'OpenPLC](../04-build/openplc-editor-commissioning.md)
- [Mise en service OPC UA](../04-build/opcua-commissioning.md)
- [Daemon serveur](../04-build/server-daemon-deployment.md)
