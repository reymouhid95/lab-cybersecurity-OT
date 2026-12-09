# Conception de HMI Cargo fondée sur les tâches

Les recommandations publiques de SIGTTO sur la HMI de salle de contrôle Cargo recommandent un processus de conception centré sur l'humain et discutent spécifiquement des affichages fondés sur les tâches pour des opérations comme le chargement.

Source officielle :
https://www.sigtto.org/publications/recommendations-for-cargo-control-room-hmi/

Le lab conçoit donc les écrans autour des **tâches de l'opérateur**, et non autour de « afficher chaque balise sur un seul tableau de bord ».

## Affichage de la tâche de chargement Cargo

L'opérateur doit répondre rapidement :

```text
Are we permitted to transfer?
Is the valve actually open?
Is the pump actually running?
Is flow responding?
Where are both tank levels?
Are pressure and level trends moving in the expected direction?
Are there active alarms/trips?
```

L'écran recommandé contient :

- les niveaux des cuves source/destination,
- la ligne de transfert,
- la position réelle de la vanne + l'état de commande,
- la commande de pompe + le retour de marche,
- le débit et sa tendance courte,
- la pression,
- l'état du permissif de transfert,
- l'état sécurité/déclenchement,
- les alarmes actives de priorité la plus haute.

Il n'a **pas** besoin des champs MBAP bruts ou des NodeIds. Ceux-ci appartiennent aux écrans de diagnostic/d'ingénierie.

## Hiérarchie d'affichage utilisée par le projet

### Niveau 1 — Vue d'ensemble navire / système

Uniquement l'état important de Cargo, Power, Propulsion, Safety et Communications.

### Niveau 2 — Vue d'ensemble domaine / tâche

Le chargement Cargo, la vue d'ensemble de la gestion de puissance ou la vue d'ensemble de la propulsion.

### Niveau 3 — Contrôle détaillé

Les permissifs, les valeurs du contrôleur, le détail des équipements et les tendances.

### Niveau 4 — Diagnostics d'ingénierie

Le mapping E/S, les adresses Modbus, les métadonnées OPC UA, la capture de paquets et la temporisation.

## Philosophie de la couleur

L'état normal est visuellement calme.

La couleur est réservée principalement à l'état anormal et à l'attention, soutenue par du texte et des formes afin que la couleur ne soit pas l'unique indice.

Le projet utilise ce principe de HMI haute performance comme guide de conception ; il ne prétend pas à la conformité ISA-101 ou SIGTTO.

## Implémentation FUXA

Importe/utilise les ressources SVG fournies dans `fuxa/widgets/` et lies-les aux nœuds OPC UA d'OpenPLC mis en service.

Utilise FUXA comme surface opérateur.

Utilise le portail pédagogique pour les explications de protocole et de sources.

Ne fusionne pas ces deux rôles.
