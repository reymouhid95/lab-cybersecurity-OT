# Flux de travail alarmes opérateur — De la condition anormale à l'investigation

Les publications publiques actuelles de SIGTTO incluent à la fois **Recommendations for Cargo Control Room HMI** et **Recommendations for Management of Cargo Alarm Systems**. La première recommande un processus de conception de HMI centré sur l'opérateur et fournit un exemple d'affichage de chargement fondé sur les tâches ; la seconde recommande une philosophie de gestion des alarmes pour les systèmes de cargaison des navires gaziers.

Sources officielles :
- https://www.sigtto.org/publications/recommendations-for-cargo-control-room-hmi/
- https://www.sigtto.org/publications/recommendations-for-management-of-cargo-alarm-systems/

Le lab utilise ces idées comme guide pédagogique. Il ne prétend pas à la conformité SIGTTO.

## Ce qu'un opérateur a besoin de savoir d'une alarme

Une alarme doit répondre à plus que :

```text
RED = BAD
```

L'apprenant doit savoir :

```text
What changed?
Why does it matter?
How urgent is it?
What should I verify first?
What would clear it?
What other alarms are causally related?
```

## Cycle de vie des alarmes

Le `alarm-engine` suit les transitions :

```text
NORMAL
  │ condition persists for activation delay
  ▼
ACTIVE / UNACK
  │ acknowledge
  ▼
ACTIVE / ACK
  │ clear condition persists for clear delay
  ▼
RETURNED TO NORMAL
```

Une entrée d'historique est écrite pour chaque transition, ce qui permet au cours de comparer l'heure d'alarme avec le PCAP et l'heure du processus.

## Hystérésis et anti-rebond

Considère la faible réserve PMS :

```text
activate below 1200 kW for 5 s
clear at/above 1500 kW for 3 s
```

L'usage de seuils d'activation/d'effacement différents empêche une alarme de chatter autour d'une frontière exacte.

## Avalanche d'alarmes versus événement en cascade

Un grand nombre de transitions peut signifier des choses différentes :

- un seul événement amorcé réel a causé de nombreuses alarmes dépendantes,
- les seuils/minuteurs sont mauvais,
- la télémétrie est instable,
- plusieurs pannes indépendantes se sont produites.

Le moteur d'alarmes expose `transitions_last_10m` et un indicateur pédagogique d'avertissement de flood. Cette métrique n'est pas une limite KPI de vrai navire ; elle existe pour que l'apprenant remarque le comportement du système d'alarmes lui-même.

## Exemple : déclenchement d'un générateur pendant un transfert Cargo

Chronologie possible :

```text
Generator 1 unavailable
      ↓
PMS reserve / frequency changes
      ↓
Bus unavailable or Cargo shed
      ↓
Cargo power unavailable
      ↓
Cargo pump speed / measured flow decay
      ↓
Cargo no-flow may appear depending on feedback/timing
```

La bonne réaction n'est pas d'investiguer cinq alarmes sans rapport indépendamment. Commence par l'événement amorcé le plus précoce et crédible et confirme le graphe de dépendances.

## Flux de travail pratique

### Lis l'affichage avant de tirer une conclusion

Le portail pédagogique est une vue en lecture seule de plusieurs services, pas un contrôleur séparé. Sa **chronique d'alarmes** lit les enregistrements du moteur d'alarmes ; il ne calcule pas un second jeu d'alarmes dans ton navigateur.

| Affichage | Ce que cela signifie | Que faire ensuite |
|---|---|---|
| Alarme active avec une priorité et une réaction | La chronique rapporte une condition active | Lis la conséquence et la première réaction ; compare les valeurs de processus et l'ordre des événements |
| Aucune alarme active rapportée par la chronique | Le point d'entrée des alarmes a renvoyé une liste valide sans enregistrements actifs | Vérifie l'état du processus et la fraîcheur de la source avant de conclure que le processus est normal |
| État des alarmes indisponible | Le portail n'a pas pu obtenir une liste d'alarmes utilisable | Considère l'état des alarmes comme inconnu ; ne l'interprète pas comme un feu vert |
| Aucune transition enregistrée | Le point d'historique a renvoyé une liste vide | Confirme que tu as capturé l'événement et l'exécution (run) voulus |
| Historique des alarmes indisponible | L'historique n'a pas pu être récupéré ou la forme de réponse était invalide | Préserve les autres preuves et investigate la connexion du service |
| `—`, `UNKNOWN` ou `?` à côté d'une valeur de modèle | Cette mesure est manquante ou le modèle n'est pas prêt | Restaure la source de données avant d'utiliser la valeur comme preuve ; un débit inconnu n'est pas un débit nul |

Le temps de réponse en haut est le temps de réception du navigateur, **pas la preuve que chaque mesure en amont est fraîche**. Un contrôle de santé du portail qui réussit prouve que le portail sert son contenu, pas que les PLC, l'historian ou le lab complet sont mis en service. Vérifie en croisé les horodatages des sources et les preuves d'exécution conservées.

Quand une requête d'instantané échoue, le tableau de bord efface les mesures précédentes au lieu de les laisser paraître en direct. Quand une seule source échoue, les réponses utilisables des autres sources restent visibles. Les messages d'alarmes sont affichés sous forme de texte, jamais exécutés comme balisage de page.

### Investigue un événement

1. Ouvre le portail pédagogique `http://127.0.0.1:8500`.
2. Garde la chronique d'alarmes visible.
3. Capture le trafic Modbus PMS et Cargo dans des terminaux séparés.
4. Exécute `./labctl demo vessel` pour la mise en service processus/E/S, ou répète via PLC après la mise en service d'OpenPLC.
5. Exporte l'historique des alarmes depuis `/history`.
6. Écris une chronologie avec :
   - la première transition de processus anormale,
   - la première activation d'alarme,
   - la réponse de commande/protectrice,
   - les alarmes dépendantes,
   - la reprise.
7. Explique quelle alarme était le meilleur symptôme du problème amorcé et quelles alarmes étaient des conséquences.

## Règle de conception

N'ajoute pas une alarme simplement parce qu'une balise existe.

Chaque nouvelle définition d'alarme nécessite :

- une condition anormale,
- une conséquence,
- une priorité,
- une réaction opérateur,
- un délai d'activation,
- une condition d'effacement,
- un délai d'effacement,
- une justification.
