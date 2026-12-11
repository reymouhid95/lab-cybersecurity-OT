# Extension de la fidélité réseau

Ce dossier est volontairement **pas** une seconde pile d'exécution.

Le lab canonique reste Docker Compose + systemd. Les travaux de fidélité réseau sont régis par `fidelity-contract.json` et par la décision d'architecture contenue dans `docs/03-architecture/network-fidelity-decision.md`.

## État actuel

`design_accepted_runtime_unvalidated`

Aucune topologie Containerlab ni aucune règle nftables active n'est publiée comme prête pour la production, car cet environnement de construction ne peut pas exécuter la séquence d'acceptation Docker/serveur.

## Première tranche verticale sur le serveur cible

1. Démarrer et mettre en service la base Compose canonique.
2. Préserver les preuves PCAP/état de référence.
3. Attacher une interface de plan de données d'extension explicite à un service appartenant à Compose.
4. Router ce chemin de test à travers un seul nœud d'application de politiques Linux.
5. Installer une règle d'autorisation explicite dérivée de `security/conduits.json` ; conserver le refus par défaut pour tout le reste.
6. Prouver le chemin autorisé à l'aide de PCAP et des compteurs de politiques.
7. Prouver qu'un chemin non déclaré est refusé.
8. Redémarrer le service Compose sélectionné.
9. Réconcilier l'extension et prouver le retour de l'identité d'interface/chemin d'origine.
10. Préserver l'exécution comme preuve avant d'étendre la topologie.

Ne pas étendre à la segmentation complète DMZ/fournisseur/OT tant que cette tranche verticale n'a pas survécu aux tests de redémarrage et de défaillance/récupération.
