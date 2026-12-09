# Déploiement du daemon serveur

La cible de référence est un serveur Linux qui exécute le lab en continu sous systemd.

## 1. Prérequis du serveur

- un Linux x86-64/ARM64 moderne,
- Docker Engine,
- Docker Compose v2,
- assez de RAM pour la pile mise en service ; **aucune exigence de RAM fixe n'est publiée avant la mesure sur le serveur cible**,
- assez de disque pour les images, les preuves conservées et au moins une sauvegarde testée ; mesure l'usage réel sur le serveur cible,
- une heure hôte synchronisée via NTP/chrony.

## 2. Configurer les secrets

```bash
./labctl setup
```

Setup crée des identifiants privés pour une nouvelle extraction et préserve les
identifiants existants. Il valide les espaces réservés et les permissions de fichiers.
Suis le [premier run sûr](first-run.md) pour un déploiement existant ; n'écrase pas les
identifiants de service initialisés avec le fichier d'exemple. Ne publie jamais `.env`.

## 3. Valider avant l'installation du daemon

```bash
./labctl commission start
```

Conserve le répertoire de run de mise en service qui a été affiché. `commission start` exécute les couches prérequis, statique et pré-PLC tout en préservant les journaux et la provenance de la source. Utilise `./labctl commission resume <run-dir>` après les étapes PLC/HMI en conditions réelles.

## 4. Installer le service

```bash
sudo ./deploy/install-systemd.sh
```

## 5. Vérifier

```bash
systemctl status lng-ot-lab
./labctl status
journalctl -u lng-ot-lab -f
```

## Accès à distance

Les ports Compose par défaut sont liés à `127.0.0.1`. Garde-les ainsi sur un serveur accessible depuis Internet. Utilise le transfert de ports SSH ou un reverse proxy/VPN authentifié durci plutôt que d'exposer OpenPLC/FUXA/InfluxDB directement.

Exemple :

```bash
ssh -L 8500:127.0.0.1:8500 -L 3000:127.0.0.1:3000 user@server
```

## Preuves de dimensionnement des ressources

Ne transforme pas une estimation d'ordinateur portable/serveur en exigence publiée. Après la mise en service, collecte des preuves en régime permanent et des preuves d'expérience représentatives :

```bash
./labctl profile-resources --samples 24 --interval 5
```

Le profileur enregistre les observations Docker CPU/mémoire/réseau/E-S de bloc/PID avec le commit Git et le hachage du manifeste de release. Il ne synthétise **pas** volontairement de limites. Les limites de ressources ne sont admises qu'après des mesures répétées de baseline et d'expérience sur le serveur cible.

Dans le cadre d'un run Gates A–G, utilise `./labctl commission run <run-dir> --gate G --samples 24 --interval 5` afin que les données de ressources soient conservées et indexées par le dossier final.

## Niveaux de préparation

`config/readiness-contract.json` sépare **process alive → reachable → commissioned → semantic ready**. Un conteneur vert ou un port TCP ouvert n'est jamais utilisé comme preuve que la logique PLC, les identités OPC UA, les horodatages du historian ou la sémantique de l'opérateur sont corrects.
