# Test d'acceptation du serveur

Voici la séquence à exécuter sur le serveur avant de déclarer le lab mis en service.

L'interface d'exécution canonique est l'orchestrateur reprenable :

```bash
./labctl commission start
./labctl commission resume evidence/commissioning/<run>
```

Il exécute le travail vérifiable par machine ci-dessous, s'arrête aux points de contrôle d'ingénierie en conditions réelles, puis emballe les preuves fournies avec la provenance du commit et les hachages SHA-256. Les jalons détaillés restent ici pour que le sens de l'acceptation reste revuable. Voir `commissioning-orchestrator.md` pour des exemples d'enregistrement et la récupération après interruption.

## Gate A — hôte et sources

```bash
./labctl preflight
./labctl test
./labctl config-check
```

Condition de réussite : aucun jalon statique/recherche/pédagogie/traçabilité en échec et la configuration Compose rendue est valide.

## Gate B — physique et E/S

```bash
./labctl build
./labctl smoke
./labctl demo pms
./labctl demo cargo
./labctl demo propulsion
./labctl demo vessel
```

Ces démos contournent délibérément le PLC. Condition de réussite : chaque modèle dynamique répond de manière causale et les E/S logiciels portent les valeurs Modbus attendues.

## Gate C — mise en service du contrôleur

Mets en service les trois projets OpenPLC en utilisant le mapping documenté. Pour chaque domaine, vérifie les balises de commande en ligne, de retour et de mesure.

Capture ensuite au moins une transaction de commande normale :

```bash
./labctl capture cargo modbus
```

Condition de réussite : le paquet, le mapping E/S et l'état en ligne du PLC racontent la même histoire.

## Gate D — voie de supervision

Pour chaque domaine :

```bash
./labctl opcua cargo
./labctl bind-plan cargo
./labctl hist-install cargo
```

Répète pour PMS et la propulsion.

Condition de réussite : aucun binding requis manquant ou ambigu ; les échantillons du historian correspondent aux valeurs PLC en direct et préservent les informations utiles de temporisation et d'état.

## Gate E — HMI opérateur

Amorce et lie FUXA, puis :

```bash
./labctl fuxa export
./labctl fuxa validate
```

Prends des captures d'écran pour le fonctionnement normal Cargo, PMS et propulsion. L'écran doit être orienté opérateur et tâche ; les diagnostics de protocole appartiennent aux vues d'ingénierie.

## Gate F — expériences de recherche

Exécute tous les IDs dans `experiments/manifest.json`. Un run n'est complet que quand les preuves requises sont présentes et que l'évaluateur peut calculer ou rapporter le résultat déclaré, ou expliquer explicitement pourquoi une métrique est indisponible.

Les preuves de publication minimales doivent inclure :

- la baseline Cargo normale,
- l'événement Cargo à flux bloqué,
- l'événement d'intégrité du capteur de débit,
- la réponse déclenchement générateur/inter-systèmes,
- la panne de refroidissement de la propulsion,
- une source Modbus inattendue,
- une interruption de supervision OPC UA.

## Gate G — persistance et récupération

Installe le daemon, redémarre le serveur et vérifie la récupération du service :

```bash
sudo ./deploy/install-systemd.sh
sudo reboot
# after reboot
systemctl status lng-ot-lab
./labctl smoke
```

Une fois le PLC, l'OPC UA, le historian et la HMI mis en service, exécute la sonde de service post-mise en service :

```bash
./labctl runtime-verify
```

Cela vérifie la santé du processus ainsi que l'accessibilité des trois points de terminaison E/S Modbus, des trois points de terminaison de gestion OpenPLC, des trois points de terminaison OPC UA, d'InfluxDB, de Grafana, de FUXA, de la chronique d'alarmes, du portail pédagogique et du coordinateur du navire. C'est un jalon d'accessibilité — pas un substitut aux preuves sémantiques de balises et d'expériences.

Puis :

```bash
./labctl backup
```

Restaure la sauvegarde via `./labctl restore` sur un hôte de test vierge avant de déclarer la récupération prête.

## Déclaration d'acceptation finale

N'écris pas « entièrement testé » tant que les Gates A–G ne sont pas tous complétés sur le serveur cible et que les preuves ne sont pas stockées avec l'enregistrement de release et d'expérience.

```bash
./labctl commission finalize evidence/commissioning/<run>
```

La finalisation sort avec un code non nul si un artefact existe seulement mais manque de PASS sémantique, a une identité Gate ou de nom de fichier erronée, référence un autre commit Git, pointe hors du run ou a un hachage de preuve incohérent.
