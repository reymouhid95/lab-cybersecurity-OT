# 02 — Comprendre le porte-gaz LNG avant la cybersécurité

## Pourquoi c'est important

Un paquet n'a aucun sens opérationnel tant que tu ne sais pas à quel système il appartient. Un porte-gaz LNG est un **système de systèmes**, pas un « réseau OT » plat et uniforme.

## Visite visuelle — l'automatisation maritime réelle

Utilise le matériel public du Kongsberg K-Chief 600 : https://www.kongsberg.com/globalassets/kongsberg-maritime/km-products/product-documents/k-chief-600-marine-automation-system/

Consulte aussi Wärtsilä Gas Solutions : https://www.wartsila.com/marine/products/gas-solutions

**Ce qu'il faut remarquer**

- les postes opérateur sont séparés du contrôle distribué et des E/S,
- l'automatisation maritime intègre plusieurs fonctions,
- des équipements et des interfaces de fournisseurs différents coexistent,
- alarmes, vues de processus et accès ingénieur sont des préoccupations distinctes.

## Accroche mémoire

```text
CARGO — POWER — MACHINERY — SAFETY — NAVIGATION
             \       |       /
              AUTOMATION
```

Ajoute ensuite **personnes/interfaces** : opérateur, ingénieur, fournisseur, terminal/quai.

## Concepts clés

### Cargo
État des réservoirs, pompes, vannes, séquence de transfert, jaugeage, contexte lié au BOG et sécurité navire/quai.

### Power
Générateurs, tableaux électriques, disponibilité du bus, partage de charge, réserve, délestage et redressement après blackout.

### Machinery / propulsion
Autorisations de démarrage, lubrification, refroidissement, état moteur/arbre et auxiliaires dépendants.

### Safety
Les fonctions de protection comme F&G/ESD ne doivent pas être réduites au contrôle de processus ordinaire.

### Navigation
Les interfaces GNSS et données maritimes ont des modèles de confiance, de synchronisation et de réseau différents de ceux du contrôle de la machinerie.

## Exemple résolu — pourquoi le contexte du domaine compte

Tu vois du trafic TCP vers un PLC suivi d'une chute de fréquence.

Sans le contexte du navire, tu pourrais rapporter une « anomalie réseau PLC ».

Avec le contexte :

```text
Generator trip
→ available generation falls
→ bus frequency/reserve changes
→ load-shedding decision
→ Cargo/Propulsion consequence
```

Maintenant ce même trafic a une histoire opérationnelle.

## Correspondance avec le lab

Le cœur exécutable modélise actuellement trois domaines couplés :

- le profil de déchargement du Cargo,
- le Power Management,
- la Propulsion/Machinerie.

La navigation et les vrais systèmes navire/quai sont enseignés avec des frontières de rejeu/référence, là où une implémentation complète serait malhonnête.

## Explique-le en 60 secondes

Pourquoi « le réseau OT du navire » est-il une simplification excessive ? Nomme cinq domaines opérationnels et une interface entre eux.

## Aller plus loin

- [LNG Carrier 101](../01-vessel/lng-carrier-101.md)
- [Marine automation reference](../01-vessel/marine-automation-reference.md)
- [Cargo system](../01-vessel/cargo-system.md)
