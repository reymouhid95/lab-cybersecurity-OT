# Dépendances révisées

Les épinglages explicites évitent la dérive silencieuse :

- OpenModelica **1.27.0** — version stable officielle (juillet 2026).
- OpenPLC Runtime **4.1.9**.
- OpenPLC Editor **4.2.10**.
- FUXA **1.3.4**.
- Telegraf **1.39.3**.
- InfluxDB OSS **2.9.1** — correctif 2.x actuellement révisé ; conserve le contrat Flux/InfluxDB v2 utilisé par ce lab tout en corrigeant les problèmes de compaction. InfluxDB 2.9 hache les jetons d'API par défaut ; conserve donc tout jeton en clair nécessaire aux clients avant de mettre à jour un volume persistant existant.
- Grafana **13.2**.
- Zeek **8.0.10 LTS** pour l'analyse des preuves.
- Containerlab **0.77.0** — extension optionnelle de fidélité réseau uniquement révisée ; non requise par l'environnement d'exécution Compose canonique.

Ne remplacez pas les images épinglées par `latest`. La documentation Docker d'InfluxDB avertit spécifiquement que la balise `latest` changera de grande ligne de produit en septembre 2026.

## Règle de mise à niveau

1. Consulter les notes de version/sécurité en amont.
2. Mettre à jour ce fichier et le chapitre sur le choix des technologies.
3. Exécuter les contrôles statiques de tests, de traçabilité et de recherche.
4. Exécuter une suite de mise en service Docker sur un serveur de test.
5. Comparer le comportement du processus de référence normal et des PCAP.
6. Pour les mises à niveau d'InfluxDB 2.9, vérifier la continuité des jetons et une sauvegarde/restauration avant d'accepter la nouvelle référence du historian.

## Dépendances de publication/CI révisées le 2026-08-27

- PyYAML **6.0.3** — dépendance CI directe exacte.
- pytest **9.1.1** — dépendance de test directe exacte.
- MkDocs Material **9.7.7** — dépendance de documentation directe exacte.
- `actions/checkout` **v6.1.0**, épinglé en CI au commit `d23441a48e516b6c34aea4fa41551a30e30af803`.
- `actions/setup-python` **v6.3.0**, épinglé en CI au commit `ece7cb06caefa5fff74198d8649806c4678c61a1`.

Les épinglages majeurs actuels de GitHub Actions sont volontairement d'une génération révisée en retard sur les lignes v7 récemment publiées, plutôt que d'adopter un nouveau majeur sans un test de migration CI spécifique au projet. Dependabot peut proposer des mises à jour, mais la règle de mise à niveau ci-dessus s'applique toujours.
