# Déploiement de recherche k3s optionnel

Le déploiement de référence reste **Docker Compose v2 + systemd** sur un seul serveur Linux.

N'utiliser k3s que lorsque Kubernetes lui-même fait partie de la question de recherche : résilience multi-nœuds, NetworkPolicy, récupération d'orchestration, observabilité CNI ou planification distribuée.

## Pourquoi pas de manifestes Kubernetes par défaut ?

Traduire aveuglément le fichier Compose affaiblirait l'expérience en changeant la sémantique d'identité/capture du réseau sans la valider. Le banc d'essai central dépend de :

- identités du plan de contrôle fixes,
- attribution de protocole,
- capture au niveau du namespace,
- topologie de service déterministe.

Un port de k3s doit définir et tester une vérité terrain équivalente avant d'être accepté.

## Critères d'acceptation pour un futur profil k3s

1. Chaque conduit PLC→I/O possède une identité de preuve stable.
2. NetworkPolicy est refuse-par-défaut avec des conduits opérationnels explicites.
3. La capture de paquets peut attribuer l'endpoint d'origine du pod/de la charge de travail.
4. Les données persistantes survivent au reprogrammation du pod.
5. Les sept expériences enregistrées produisent un ordonnancement/métriques d'événements équivalent dans la tolérance documentée.
6. `research_gate.py` et une suite d'intégration k3s dédiée passent.

Ne pas déployer Kubernetes simplement parce qu'il est plus à la mode que Compose.
