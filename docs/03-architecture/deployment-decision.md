# Décision de déploiement — Laboratoire toujours actif sur serveur unique

## Décision

Le déploiement de référence est **Docker Compose v2 géré par systemd sur un seul serveur Linux**.

Kubernetes/k3s est un exercice optionnel de mise à l'échelle, pas le runtime par défaut.

## Pourquoi

Le laboratoire n'est pas une application web sans état. Il enseigne volontairement des conduits OT fixes, des captures de protocoles, des identités source/destination stables, des espaces réseau côté service et une injection de pannes reproductible. Une topologie Compose sur hôte unique préserve ces propriétés avec moins de bruit d'infrastructure.

Les recommandations de production de Docker soutiennent explicitement Compose sur un seul serveur et préconisent des surcharges de production ainsi que des politiques de redémarrage. K3s est une distribution Kubernetes légère très performante pour les usages edge/homelab/IoT, mais un réseau CNI/overlay ajoute une abstraction réseau supplémentaire qui est inutile pour l'expérience de référence et rend l'attribution des paquets plus difficile.

## Quand choisir k3s

Utilise k3s lorsque la question de recherche porte elle-même sur :

- la résilience de l'orchestration,
- l'ordonnancement multi-nœuds,
- Kubernetes NetworkPolicy,
- l'isolation des runtimes de conteneurs,
- l'observabilité distribuée.

Ne migre pas simplement pour faire paraître l'architecture plus sophistiquée.

## Fonctionnement du daemon

```bash
./labctl setup
./labctl preflight
sudo ./deploy/install-systemd.sh
```

Ensuite :

```bash
systemctl status lng-ot-lab
journalctl -u lng-ot-lab -f
```

## Politique d'upgrade

Les dépendances sont épinglées. N'upgrade qu'après :

1. la consultation des notes de version/sécurité en amont,
2. la mise à jour de `DEPENDENCIES.md`,
3. l'exécution de l'ensemble de la suite de tests statiques,
4. l'exécution d'une suite de mise en service Docker sur un serveur de test,
5. la comparaison du comportement PCAP/état de référence.
