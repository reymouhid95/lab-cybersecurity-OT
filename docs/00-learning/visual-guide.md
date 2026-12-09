# Guide visuel : processus, signal, paquet

Commence par une question : **une pompe indique qu'elle tourne, mais le flux
Cargo est nul. Quelle observation permettrait de distinguer un tuyau bloqué d'une
mauvaise mesure de flux ?** Tu n'as pas besoin de Docker pour ce guide. Les
illustrations sont du matériel pédagogique original, basé sur le modèle et le
mapping E/S du dépôt. Ce ne sont pas des résultats d'exécution capturés.

## 1. Comprendre ce qui circule

![Chemin liquide Cargo, dépendance à l'alimentation électrique et signaux commande/retour indépendants](../assets/visuals/cargo-system.svg)

Lit le chemin plein depuis l'inventaire du navire à travers la pompe et la vanne
jusqu'à la frontière de réception. Pendant le déchargement, le niveau de la
source devrait baisser et le niveau de réception monter. L'alimentation
électrique au-dessus du chemin est nécessaire au fonctionnement de la pompe. Les
chemins de signal bleus représentent des informations de contrôle, pas du
liquide.

Le lab représente un banc de pompes et des inventaires agrégés. Il ne reproduit
pas toute la tuyauterie du navire, la thermodynamique cryogénique ni les
équipements du terminal. Le récepteur côté terre est un proxy de bilan de masse ;
ce n'est pas un autre réservoir de cargo à bord.

**Prédit :** si seul le transmetteur de flux développe un biais positif, le
transfert réel de liquide devrait-il augmenter ? Non. Une panne de mesure change
ce que le système de contrôle voit ; elle ne fournit pas par elle-même plus de
puissance de pompe et n'ouvre pas une vanne.

## 2. Suivre un nombre à travers les couches

![Conversion et publication du signal de flux à travers le modèle, le registre d'entrée, le PLC et OPC UA](../assets/visuals/flow-signal.svg)

Ici, 0.5 et 1800 représentent le même flux dans des unités différentes. Le modèle
utilise m³/s ; le registre Cargo stocke des m³/h entiers. Multiplier à nouveau
par 3600 dans le PLC créerait une erreur. La source PLC convertit volontairement
le type entier sans autre conversion d'unité.

Lis la [leçon complète sur les signaux](../02-ot-foundations/signals-and-io.md)
pour les E/S numériques, la mise à l'échelle analogique, la quantification et
les espaces d'adresses Modbus.

## 3. Lire la représentation du protocole

![Requête et réponse Modbus construite pour lire le registre d'entrée Cargo numéro deux](../assets/visuals/modbus-flow-read.svg)

Ces octets sont un exemple construit. Ta capture peut lire plusieurs registres
dans une seule transaction et utiliser un identifiant de transaction différent.
Localise l'adresse de départ demandée et le nombre avant de décider quelle
valeur retournée est le flux.

Modbus n'encode pas les mots « Cargo flow in m³/h » dans cette réponse. Tu
obtiens le sens à partir de la [carte E/S générée](../08-reference/generated-io-map.md).
Une adresse sans son type d'objet est incomplète : le registre d'entrée 2 et le
registre de maintien 2 sont des objets différents.

## 4. Prendre une décision d'enquête

| Observation après stabilisation des transitoires | Ce que cela suggère | Ce qu'il faut vérifier ensuite |
|---|---|---|
| Commande ON, retour pompe OFF, pas de flux | Problème d'actionnement, d'alimentation ou de retour | Alimentation PMS, vitesse de la pompe et panne d'équipement injectée |
| Retour pompe ON, vanne ouverte, flux mesuré faible | Problème de chemin hydraulique ou mesure trompeuse | Flux réel du modèle et mouvement du niveau de réservoir |
| Flux mesuré qui augmente sans correspondre au flux réel ni au changement de taux de niveau | Un biais du chemin de mesure est un candidat | Compare `flow` avec `flowMeasured` et l'encodage du registre |
| Valeur PLC périmée alors que le temps du modèle avance | Un problème de communication/publication est un candidat | Transactions Modbus, qualité OPC UA et horodatages |

Ce sont des hypothèses, pas des diagnostics automatiques. Dans une installation
réelle, tu n'as pas une API de vérité `flow` parfaite. Le modèle pédagogique
fournit cette comparaison pour que tu comprennes pourquoi les mesures
indépendantes comptent.

## Essaie et explique

Utilise le [premier lancement sûr](../04-build/first-run.md), puis la
[première enquête Cargo](../06-scenarios/first-cargo-investigation.md). Avant de
déclencher une panne, écris ta prédiction pour la commande, le retour, le flux
réel et le flux mesuré. Ensuite, explique quelle observation a changé ton
diagnostic.

Le prochain chapitre du cours est les [fondations OT](../course/03-ot-foundations.md).
Pour un contexte matériel réel, inspecte la séparation simulateur/cible HIL dans
[l'étude PMS du méthanier de Lee](https://www.mdpi.com/2077-1312/12/7/1236).
Ce banc de test externe inclut des équipements physiques ; nos diagrammes
décrivent ce lab logiciel.
