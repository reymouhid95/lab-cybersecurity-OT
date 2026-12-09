# Power Management System — Dépendance électrique dynamique

## Visite visuelle — banc d'essai PMS LNGC réel

Utilise Lee (2024), en particulier les figures 3, 9, 10 et 11 : https://www.mdpi.com/2077-1312/12/7/1236

**Remarque :** simulation générateur/consommateur, PMS/MSBD cible, configuration réseau et IHM de suivi de condition. **Correspondance au lab :** notre installation PMS, le contrôleur OpenPLC, les E/S Modbus et FUXA/historian séparent les mêmes rôles pédagogiques. **Limite :** le nôtre est défini par logiciel, pas un HIL matériel.

Le module PMS existe parce que le Cargo, l'automatisation et les auxiliaires de machinerie dépendent de la disponibilité électrique. Ce n'est pas un tag décoratif `frequency = 59.8`.

## Référence marine réelle

ABB décrit les PEMS maritimes comme une couche intégrée de gestion de puissance/énergie du navire connectée aux tableaux de distribution, aux dispositifs de protection et aux contrôleurs. Le matériel public K-Chief de Kongsberg montre de même l'intégration avec la commande de l'installation électrique du navire.

Références officielles :
- https://new.abb.com/marine/systems-and-solutions/digital/control-and-monitoring/PEMS
- https://www.kongsberg.com/contentassets/8718109b78554cd0820b221c499a3442/k-chief-data-sheet.pdf

Le modèle exécutable est neutre vis-à-vis des fournisseurs et ne reproduit pas la logique propriétaire ABB/Kongsberg.

## Ce qui est modélisé

```text
Gen 1 prime mover ─► breaker ─┐
                              ├──► AC bus ─► hotel/aux load
Gen 2 prime mover ─► breaker ─┘          ├──► Cargo electrical load
                                         └──► machinery auxiliary load
```

L'état dynamique comprend :

- le démarrage du prime mover du générateur,
- le retour de disponibilité,
- la permission de synchronisation simplifiée,
- la commande/le retour du disjoncteur,
- la réponse en kW du générateur,
- la charge totale,
- la fréquence du bus,
- la tension simplifiée,
- la réserve tournante,
- la sous-fréquence,
- le blackout,
- le délestage de charge.

## Équilibre de puissance

La relation pédagogique centrale est :

```text
generation - demand - frequency damping
                    ↓
              d(frequency)/dt
```

Si la charge dépasse la réponse de génération en ligne, la fréquence baisse. Mettre de la génération supplémentaire en ligne augmente la capacité/réserve disponible.

## Pourquoi le modèle Cargo compte ici

Le PMS n'a pas besoin d'un `Cargo = 2500 kW` en dur dans l'exercice intégré du navire.

Le Vessel Coordinator écrit **la charge de pompe Cargo calculée** dans :

```text
externalCargoLoadKW
```

Le PMS calcule ensuite :

```text
cargoLoadActualKW
TotalLoadKW
spinningReserveKW
frequencyHz
```

Si un délestage du Cargo est commandé, `cargoLoadActualKW` devient zéro et le coordinateur retire la disponibilité de puissance du Cargo.

## Séquence générateur 1 / générateur 2

La logique pédagogique IEC 61131-3 fournie utilise :

```text
Plant Enable
   ↓
Gen 1 start
   ↓
Gen 1 ready + sync permissive
   ↓
Gen 1 breaker
   ↓
live bus established
   ↓
load / reserve evaluated
   ↓
Gen 2 starts only when required
```

Cela évite l'erreur de lab courante où `reserve = 0` sur un bus mort démarre immédiatement tous les générateurs.

## Frontière de synchronisation

Le modèle expose une **permission de correspondance de fréquence simplifiée**. Il n'implémente pas un synchroniseur de générateur complet avec :

- l'appariement d'angle de phase,
- l'appariement de tension détaillé,
- la dynamique d'AVR,
- le comportement du relais de contrôle de synchronisme.

Le PLC doit voir la permission simplifiée avant de fermer le disjoncteur du deuxième générateur.

## Délestage de charge

Le contrôleur pédagogique utilise des seuils de fréquence par paliers :

```text
frequency < 57.5 Hz → shed Cargo
frequency < 57.0 Hz → shed hotel/auxiliary load
```

Ce sont des **seuils de lab**, pas des réglages de navire réels.

## Démarche de mise en service avant PLC

Exécute :

```bash
./labctl build
./labctl demo pms
```

Suis cette séquence :

1. La commande de démarrage du générateur 1.
2. La vitesse du prime mover monte au lieu de basculer instantanément.
3. `gen1Ready` devient vrai.
4. La commande du disjoncteur est appliquée.
5. Le bus devient sous tension à la fréquence de référence pédagogique.
6. La charge hotel est appliquée.
7. La demande Cargo est ajoutée.
8. La charge totale monte et la réserve tournante baisse.
9. Le générateur 2 démarre.
10. Le générateur 2 atteint l'état prêt/synchronisé.
11. Le deuxième disjoncteur se ferme.
12. La capacité/réserve disponible augmente.

Capture :

```bash
./labctl capture pms modbus
```

Inspecte ensuite la signification des registres dans `docs/08-reference/generated-io-map.md`.

## Exercice intégré de perte de puissance

Après la séquence autonome, exécute :

```bash
./labctl demo vessel
```

La leçon clé est le diagnostic inter-systèmes :

```text
Cargo flow disappears
```

peut s'expliquer par :

```text
PMS bus lost / Cargo load shed
```

plutôt que par une panne du PLC Cargo ou de la pompe.

## Limites explicites

Le modèle ne réalise pas :

- d'études de court-circuit,
- de coordination de relais de protection,
- de transitoires électromagnétiques de machine,
- d'études d'harmoniques/qualité de puissance,
- de commande réelle de synchroniseur/AVR,
- d'algorithmes de partage de charge propriétaires.

C'est un modèle pédagogique d'exploitation et de cybersécurité dynamique.
