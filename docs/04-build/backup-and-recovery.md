# Sauvegarde et récupération

Un lab de recherche toujours en marche doit être récupérable, pas simplement redémarrable.

## Sauvegarde de référence à froid

```bash
./labctl backup
```

La sauvegarde de référence met la pile Compose en pause avant d'exporter les volumes Docker persistants, capture le dépôt et la configuration sans `.env`, crée `SHA256SUMS`, puis restaure l'état d'exécution précédent. Le fichier de secrets est volontairement exclu et doit être récupéré via un processus de gestion des secrets distinct.

L'état d'exécution préservé inclut les FMUs, trois volumes de données OpenPLC, les données d'alarmes et l'état d'InfluxDB. Les PCAP et les preuves d'expériences conservés doivent être archivés séparément selon le protocole d'étude.

## Restauration protégée

```bash
./labctl restore backups/<timestamp> --yes
# only when intentionally replacing non-empty runtime state:
./labctl restore backups/<timestamp> --yes --force
```

La restauration vérifie chaque entrée SHA-256 avant de toucher à l'état d'exécution et refuse d'écraser des volumes non vides sauf si `--force` est explicite. Une restauration de fichiers réussie **n'est pas** un PASS de récupération.

## Acceptation de la récupération

Sur un serveur cible propre, répète les Gates A–G du test d'acceptation du serveur, puis relance au moins une baseline Cargo et une expérience inter-systèmes. Préserve le temps de restauration, le commit Git, le manifeste des checksums de sauvegarde, les preuves d'exécution et tout écart.
