# Orchestrateur de mise en service

L'orchestrateur de mise en service transforme le test d'acceptation du serveur cible en une exécution de preuves reprenable. Il exécute chaque étape vérifiable machine, s'arrête aux observations qui nécessitent l'OpenPLC ou la HMI en direct, copie les preuves fournies dans l'exécution, produit leur hachage et refuse l'acceptation finale tant que chaque artefact des Gate A à G n'est pas valide.

Il ne fait **pas** disparaître les actions d'OpenPLC Editor, les captures d'écran, les redémarrages ou les tests de restauration. Ce sont de vrais travaux de mise en service. Il rend le travail restant explicite et empêche qu'un contrôle de santé de service ou un `PASS` écrit à la main soit promu en preuve.

## Avant de commencer

Utilise un clone propre du commit Git visé. Configure `.env`, mets son mode à `0600` et garde les services sur leurs liaisons en boucle locale / gestion privée.

```bash
git status --short
./labctl setup
```

L'orchestrateur refuse un arbre Git sale. Chaque exécution prend un instantané (snapshot) du commit/arbre Git, du manifeste de release, du plan de mise en service et du contrat de dossier. Les commandes suivantes s'arrêtent si l'une de ces entrées change.

La configuration préserve les identifiants existants et valide le fichier privé. Pour un nouvel
hôte ou un checkout avec des modifications locales, complète d'abord la [première exécution sûre](first-run.md).

## Démarre les Gate A et B

```bash
./labctl commission start
```

Cela crée `evidence/commissioning/<timestamp>-gates-a-g/` et exécute :

- Gate A : preflight, gates statiques/recherche complets, validation Compose rendue sans interpolation de secrets ;
- Gate B : build FMU/conteneur, smoke du runtime, **d'abord le PMS pour établir l'alimentation**, Cargo, Propulsion, et la démo inter-domaines. Une étape échouée arrête cette séquence.

La commande imprime le répertoire d'exécution. Conserve ce chemin exact pour toutes les commandes suivantes :

```bash
RUN=evidence/commissioning/<timestamp>-gates-a-g
./labctl commission status "$RUN"
```

Un code de sortie `0` signifie que l'étape automatique invoquée s'est terminée, `2` signifie qu'une validation a échoué, et `3` signifie que la gate suivante nécessite des preuves en direct/manuelles.

## Préserve et diagnostique une exécution partielle

Ne sélectionne pas une exécution simplement parce que son répertoire est le plus récent. Utilise le chemin exact
imprimé quand tu as commencé cette session d'acceptation. `status` est en lecture seule et
rapporte les preuves conservées ; ce n'est pas un nouveau contrôle de santé en direct. Son code de sortie
n'est pas la décision d'acceptation — lis les lignes de gate et le résultat final.

Avant que la commande CLI `run`, `resume`, `record` ou `finalize` ne modifie une exécution existante, elle
copie cette exécution entière vers `evidence/commissioning/history/<run-name>/before-*/run`.
Cela préserve les journaux, hachages et pièces jointes précédents avant une nouvelle tentative ou un remplacement
délibéré. Ce sont des copies indépendantes, pas des liens durs. Prévois de l'espace disque pour
chaque copie ; une copie échouée annule l'opération. Garde un seul opérateur par exécution — les commandes de mise en service
concurrentes ne sont pas prises en charge. L'historique est privé, ignoré par Git,
et doit être inclus dans ta politique de rétention/sauvegarde des preuves.

Si un point de contrôle échoue :

```bash
./labctl commission status "$RUN"
```

Inspecte la liste `commands` de l'artefact échoué pour l'`exit_code` non nul et son
chemin `log` relatif à l'exécution. Examine les journaux localement et masque les identifiants avant de partager.
Corrige la cause, puis `./labctl commission resume "$RUN"`. Les profils de ressources
échoués sont retentés ; les preuves manuelles invalides sont signalées au lieu d'être silencieusement ignorées.
Aucun enregistreur ne peut déterminer si ton observation de capture d'écran est véridique :
l'opérateur doit l'inspecter, et ne doit pas copier le texte d'exemple d'observation
s'il ne décrit pas ce qui s'est réellement passé.

Ne fais pas de pull ni ne modifie les sources pendant une exécution. `finalize` et `resume` vérifient maintenant explicitement
les sources actuelles propres par rapport à l'instantané figé, y compris quand chaque
gate déjà stockée dit PASS. Un changement de source nécessite une nouvelle exécution de mise en service ;
ne modifie jamais la provenance de l'ancienne exécution pour la faire correspondre.

## Gate C — enregistrer les preuves PLC en direct

Déploie et exécute les trois projets OpenPLC en utilisant la carte E/S générée. Conserve les exports/captures d'écran d'état en ligne et une capture de paquet Modbus normale. Puis enregistre les preuves avec les libellés imposés par `commissioning/commissioning-plan.json` :

```bash
./labctl commission record "$RUN" plc-commissioning.json \
  --evidence cargo-online=/path/cargo-online.png \
  --evidence pms-online=/path/pms-online.png \
  --evidence propulsion-online=/path/propulsion-online.png \
  --evidence normal-modbus-pcap=evidence/live/cargo/modbus.pcap \
  --operator "$USER" \
  --note "All three PLCs were online; the retained Cargo transaction matched command, feedback and process response."

./labctl commission record "$RUN" plc-io-map-review.json \
  --evidence cargo-map=/path/cargo-map.txt \
  --evidence pms-map=/path/pms-map.txt \
  --evidence propulsion-map=/path/propulsion-map.txt \
  --operator "$USER" \
  --note "Every commissioned Editor address was compared with the generated map and no address drift remained."
```

Les fichiers sources sont copiés sous le répertoire `attachments/` de l'exécution. Leurs hachages — pas les chemins originaux — deviennent des preuves d'acceptation.

## Gate D — découvrir et lier l'OPC UA en direct

```bash
./labctl commission resume "$RUN"
```

Une fois la Gate C passée, `resume` exécute la découverte en direct, la génération du plan de liaison (binding-plan), l'installation/recréation de l'historian et les contrôles de fraîcheur pour Cargo, PMS et Propulsion. Toutes les sorties de découverte et de liaison sont écrites à l'intérieur de cette exécution de mise en service. Une balise pédagogique manquante ou ambiguë bloque la Gate D.

## Gate E — enregistrer la HMI et la baseline normale

Lie FUXA aux mêmes nœuds en direct découverts, exporte le projet et conserve des captures d'écran orientées tâches plus une exécution Cargo normale vérifiée :

```bash
./labctl commission record "$RUN" hmi-alarm-review.json \
  --evidence cargo-screen=/path/cargo.png \
  --evidence pms-screen=/path/pms.png \
  --evidence propulsion-screen=/path/propulsion.png \
  --evidence alarm-screen=/path/alarms.png \
  --evidence fuxa-export=evidence/fuxa/fuxa-project.json \
  --operator "$USER" \
  --note "Operator views showed the commissioned tags and the alarm view preserved the observed live chronology."

./labctl commission record "$RUN" normal-baseline-run.json \
  --evidence baseline-run=evidence/runs/<normal-run> \
  --operator "$USER" \
  --note "EXP-CARGO-NORMAL completed with file-backed evidence and passed semantic evaluation."
```

L'enregistreur de baseline normale vérifie l'exécution complète `EXP-CARGO-NORMAL`,
vérifie qu'elle provient du commit propre de cette exécution de mise en service, et conserve une
copie hachée du répertoire entier. Trois fichiers de métadonnées sans leurs preuves brutes
ne constituent pas une baseline acceptée. La gate d'exécution répétée conserve de la même manière des
répertoires d'exécution complets vérifiés ; prévois de l'espace disque pour ces copies d'acceptation.

## Gate F — indexer les expériences répétées

Exécute les sept expériences enregistrées au moins trois fois depuis le même commit Git propre. Évalue et vérifie chaque exécution. Puis :

```bash
./labctl commission run "$RUN" --gate F --experiment-root evidence/runs
```

L'orchestrateur rejette les exécutions sales, les commits mélangés, les index de preuves manquants et les évaluations échouées. Il relance la vérification d'intégrité, agrège chaque expérience séparément, préserve les métriques indisponibles et exige le nombre minimal de répétitions configuré. L'ensemble minimal de publication est donc de 21 exécutions vérifiées, pas sept démonstrations ponctuelles.

## Gate G — persistance, restauration et ressources

Installe le daemon, conserve les observations d'avant/après redémarrage, exécute `runtime-verify`, effectue une sauvegarde à froid et vérifie une restauration sur un hôte de test propre. Enregistre les preuves :

```bash
./labctl commission record "$RUN" reboot-persistence.json \
  --evidence before-reboot=/path/before.txt \
  --evidence after-reboot=/path/after.txt \
  --evidence service-status=/path/systemctl-status.txt \
  --evidence runtime-verify=/path/runtime-verify.txt \
  --operator "$USER" \
  --note "The host boot ID changed and the commissioned services recovered before runtime verification passed."

./labctl commission record "$RUN" backup-restore.json \
  --evidence backup-checksums=/path/SHA256SUMS \
  --evidence restore-verification=/path/restore-verify.txt \
  --evidence restored-runtime=/path/restored-runtime-verify.txt \
  --operator "$USER" \
  --note "A checksum-verified cold backup was restored on a clean host and the commissioned runtime passed verification."

./labctl commission run "$RUN" --gate G --samples 24 --interval 5
```

Le profilage des ressources enregistre uniquement des mesures ; il n'invente pas de limites de déploiement.

## Finalisation

```bash
./labctl commission finalize "$RUN"
```

La finalisation valide chaque artefact JSON requis, son identité de Gate et de nom de fichier, `pass=true`, le commit Git figé, chaque chemin de preuve conservé et chaque hachage SHA-256. Elle écrit `acceptance-dossier.json` et sort avec un code non nul sauf si les Gate A–G passent toutes.

Si le travail est interrompu, utilise :

```bash
./labctl commission resume "$RUN"
```

`resume` exécute la gate automatique sûre suivante ou imprime les libellés de preuve exacts requis pour le prochain point de contrôle en direct.

## Limite de la revendication

Un dossier complet permet d'affirmer que ce commit a passé le processus d'acceptation du serveur cible documenté avec preuves conservées. Cela ne rend pas les modèles approuvés par un classement (class-approved), ne valide pas la PKI de production, ne prouve pas chaque affirmation de cybersécurité et ne remplace pas l'analyse expérimentale répétée.
