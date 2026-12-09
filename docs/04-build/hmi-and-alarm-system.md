# HMI opérateur et système d'alarmes

Le lab sépare maintenant le **contrôle opérateur**, l'**ingénierie/apprentissage** et l'**analyse historique**.

## Visite visuelle

Ne conçois pas la vue opérateur à partir d'un modèle de tableau de bord web. Étudie :

- les recommandations SIGTTO Cargo Control Room HMI : https://www.sigtto.org/publications/recommendations-for-cargo-control-room-hmi/
- le matériel de panneau opérateur Kongsberg K-Chief : https://www.kongsberg.com/globalassets/kongsberg-maritime/km-products/product-documents/343101_tcp_datasheet_kchief600.pdf

Puis compare ces principes à la capture d'écran FUXA réalisée sur ton lab réellement en cours d'exécution.

## Pourquoi c'est important

Un lab de formation fait souvent tout faire par le tableau de bord. Une vraie automation sépare les responsabilités :

- le PLC exécute la logique de commande,
- la HMI présente l'état et les commandes opérateur,
- le système d'alarmes gère les conditions anormales,
- l'historian stocke les données temporelles,
- le portail pédagogique explique l'implémentation.

La HMI ne doit pas devenir un second contrôleur.

## Affichage opérateur

Le projet inclut FUXA comme surface d'ingénierie SCADA/HMI à :

```text
http://127.0.0.1:1881
```

FUXA est une plateforme SCADA/HMI web open source avec connectivité Modbus et OPC UA, un éditeur SVG, des alarmes, un acquittement d'alarme et un historique d'alarmes.

### Connexion finale recommandée

```text
OpenPLC OPC UA server
        ↓
FUXA OPC UA client
        ↓
operator displays / alarms
```

Cela maintient intentionnellement la couche opérateur au-dessus du contrôleur plutôt que de connecter la HMI directement au runtime physique.

## Philosophie d'affichage

Les documents publics ISA sur les pratiques de HMI haute performance insistent sur des affichages normaux en niveaux de gris/atténués et sur une utilisation rare et significative de la couleur pour les conditions anormales. Le projet suit l'esprit de ces recommandations sans prétendre à la conformité ISA-101.

Utilise :
- un fond neutre,
- des contours d'équipement fins,
- des valeurs numériques à proximité de l'équipement concerné,
- des tendances là où la vitesse de changement compte,
- la couleur principalement pour les conditions anormales,
- un texte/une forme en plus de la couleur, pour que le sens d'une alarme ne dépende pas uniquement de la couleur.

Évite :
- les dégradés décoratifs,
- du vert/rouge partout,
- des tuyaux animés qui n'apportent pas d'information,
- des cadrans géants pour chaque valeur,
- une couleur d'état normal qui entre en concurrence avec les alarmes.

## Hiérarchie d'affichage

### Niveau 1 — Vue d'ensemble du navire
Affiche les états Cargo / Power / Propulsion / Safety et uniquement les anomalies les plus importantes.

### Niveau 2 — Vue d'ensemble d'un domaine
Exemple : vue d'ensemble du transfert Cargo avec cuve source, cuve de destination, vanne, pompe et tendances clés.

### Niveau 3 — Processus détaillé
E/S détaillées, permissifs, variables du contrôleur et état des alarmes.

### Niveau 4 — Diagnostic
Mapping Modbus brut, métadonnées OPC UA, capture de paquets, temporisation du contrôleur et diagnostics de communication.

## Alarme ≠ événement ≠ déclenchement

**Événement** : quelque chose s'est passé et doit être enregistré.

**Alarme** : une condition anormale nécessitant une réaction opportune de l'opérateur.

**Déclenchement (trip)** : action de commande protectrice qui met l'équipement/le processus vers un état sûr.

La chronique d'alarmes du lab utilise un cycle de vie simple :

```text
NORMAL
  ↓ condition true
ACTIVE / UNACK
  ↓ acknowledge
ACTIVE / ACK
  ↓ condition clears
RETURNED TO NORMAL
```

Le service séparé `alarm-engine` enregistre les transitions dans SQLite et expose des API d'état actuel/historique pour l'enseignement. FUXA doit être configuré avec les alarmes opérateur correspondantes une fois le projet OPC UA mis en service.

## Table initiale de rationalisation des alarmes

| Alarme | Priorité | Déclencheur | Signification pour l'opérateur | Première réaction |
|---|---|---|---|---|
| Cargo destination HH | Haute | destination ≥ 0.95 m dans le modèle | le transfert approche de la limite de destination modélisée | vérifier la séquence de transfert et la condition d'arrêt |
| Cargo source LL | Haute | source ≤ 0.08 m | la source est presque épuisée | arrêter le transfert / vérifier l'état de la source |
| Cargo pas d'écoulement | Moyenne | pompe + retour de vanne mais débit quasi nul | l'équipement dit qu'il tourne mais la réponse du processus est absente | inspecter la commande, le retour et la voie de processus |
| PMS sous-fréquence | Haute | bus < 58.5 Hz dans le modèle de formation | l'équilibre génération/charge est dégradé | vérifier la génération, le shed de charge et l'état des disjoncteurs |
| PMS blackout | Critique | bus indisponible | l'alimentation électrique est perdue | établir l'état électrique et la séquence de reprise |
| Propulsion lubrification basse | Critique | moteur en marche et pression < 2 bar | risque de dommage mécanique | retirer l'enabler du moteur / inspecter le système de lubrification |
| Propulsion refroidissement haute | Haute | liquide de refroidissement > 92 °C | contrainte thermique | réduire la charge / inspecter le refroidissement |

Ces seuils sont des **réglages du modèle de formation**, pas des limites d'exploitation d'un vrai navire.

## Portail pédagogique

Ouvre :

```text
http://127.0.0.1:8500
```

C'est volontairement **pas** la HMI opérateur. Il explique la chaîne des sources à travers Cargo, PMS et la propulsion et montre la chronique pédagogique des alarmes.


## Spécifications de construction

Continue avec :

- `task-based-hmi-design.md` — hiérarchie des écrans et conception de la tâche de chargement Cargo,
- `alarm-rationalization.md` — cycle de vie des alarmes, retards et rationalisation,
- `fuxa-commissioning.md` — connecter la HMI opérateur à l'OPC UA d'OpenPLC.

Des ressources de conception importables sont fournies dans `fuxa/widgets/`.
