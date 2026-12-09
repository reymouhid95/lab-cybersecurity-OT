# 01 — Que construisons-nous ?

## Pourquoi c'est important

Un cyber range peut être impressionnant tout en enseignant très peu. Ce projet a un objectif plus strict : construire un **banc d'essai OT cyberphysique défini par logiciel**, reproductible et orienté vers le Cargo de type LNG, où un ingénieur peut tracer un événement depuis la dynamique du processus jusqu'à l'état du contrôleur, le trafic des protocoles, la visibilité opérateur et les preuves d'investigation.

## Expliquer le projet avant de nommer les outils

Utilise cette explication :

> Le lab modélise un transfert de Cargo dont la pompe dépend du système
> électrique du navire. Il crée ensuite des défautes contrôlées et préserve les
> preuves du processus, du PLC, des paquets, des alarmes et du historian. L'apprenant doit expliquer ce qui s'est passé physiquement et quelles
> observations soutiennent cette conclusion. C'est un banc d'enseignement et de
> recherche, pas la réplique d'un navire en particulier.

Si cette affirmation n'est pas claire, ne commence pas par Docker, Modelica ou OPC UA. Commence par la question Cargo ci-dessous.

## Visite visuelle — commence par l'incident

![Le processus Cargo du lab, l'alimentation électrique et les signaux de contrôle indépendants](../assets/visuals/cargo-system.svg)

Ce schéma original montre le modèle que tu vas faire fonctionner : inventaire du navire, pompe, vanne et limite de réception à quai. Suis le trajet du liquide, puis demande-toi ce qui change si le PMS cesse d'alimenter la pompe en électricité. Lis le [guide visuel](../00-learning/visual-guide.md) pour tracer le même processus jusqu'à un signal et un paquet, et ce avant d'installer quoi que ce soit.

## Ce qu'un article a changé

Lee (2024), [*Development of Hardware-in-the-Loop Simulation Test Bed to Verify and Validate Power Management System for LNG Carriers*](https://www.mdpi.com/2077-1312/12/7/1236),
teste le partage de charge, le démarrage des générateurs dépendant de la charge, la prévention du blackout et le comportement de charge préférentiel.

Cela a conduit à quatre comportements du PMS observables dans ce lab :

- deux générateurs en ligne partagent la demande ;
- une faible réserve peut démarrer le deuxième générateur ;
- le modèle expose l'état de sous-fréquence et de blackout ;
- le PLC décharge le Cargo avant la charge hôtel quand la fréquence baisse.

Tu testes ces comportements avec `EXP-PMS-GEN-TRIP` ; l'évaluateur exige la coupure, la perte du disjoncteur, la dérive fréquence/blackout et la conséquence navire en aval, dans cet ordre. L'article n'a **pas** fourni les puissances nominales des générateurs, les seuils ni les équations du projet. Cette implémentation est en software-in-the-loop, pas le banc HIL physique de Lee.

Les autres décisions « article vers code » sont listées dans
[What the Research Changed](../09-research/research-to-model-matrix.md).

## Accroche mémoire

```text
MODEL → CONTROL → COMMUNICATE → OBSERVE → INVESTIGATE
```

Si l'une de ces cinq couches manque, le lab est incomplet.

## Exemple résolu

Suppose que l'API du modèle affiche `flowMeasured = 0.5 m³/s`, tandis que le PLC affiche `Flow_m3h = 1800`. Les deux concordent : 0.5 × 3600 = 1800. Le registre d'entrée 2 stocke des m³/h entiers, donc le PLC ne doit pas appliquer cette conversion une seconde fois.

La [leçon sur les signaux](../02-ot-foundations/signals-and-io.md) détaille l'encodage, et la [première investigation Cargo](../06-scenarios/first-cargo-investigation.md) montre où trouver le registre dans une capture réelle.

Ce projet demande :

1. Quelle équation de processus a produit l'état physique ?
2. Quel registre d'E/S virtuel représente la mesure ?
3. Quelle réponse Modbus a transporté la valeur ?
4. Quel symbole du PLC l'a consommée ?
5. Quel nœud OPC UA l'a publiée ?
6. Quel échantillon du historian l'a stockée ?
7. Quelle preuve indépendante la soutient ou la contredit ?

Cette chaîne est l'artefact de recherche.

## Action de laboratoire

Avant de démarrer les conteneurs :

```bash
./labctl preflight
./labctl test
./labctl config-check
```

Ensuite, lis `docs/03-architecture/software-realism.md` et classe chaque composant majeur comme simulation, émulation, implémentation logicielle réelle, rejeu ou référence.

## Preuves à collecter

Crée un run avec :

```bash
./labctl new-run EXP-CARGO-NORMAL
```

Le répertoire du run n'est pas encore une « preuve ». C'est une liste de contrôle des preuves que tu dois encore collecter.

## Explique-le en 60 secondes

Explique pourquoi ceci **n'est pas** une réplique numérique d'un porte-gaz LNG précis, mais peut quand même être un banc de recherche OT maritime défendable.

## Aller plus loin

- [Research framework](../09-research/research-framework.md)
- [Software realism](../03-architecture/software-realism.md)
- [Engineering review](../08-reference/engineering-review.md)
