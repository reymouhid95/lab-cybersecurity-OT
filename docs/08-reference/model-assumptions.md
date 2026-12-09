# Hypothèses des modèles et frontières de réalisme

Les modèles sont conçus pour l'enseignement du contrôle et de la cybersécurité, pas pour l'architecture navale, l'approbation par la classification ou le dimensionnement des équipements.

## Cargo

Le modèle Cargo comprend :

- deux états de cuve,
- la montée/arrêt de la pompe,
- le déplacement de la vanne motorisée,
- l'influence de la charge hydraulique,
- le retard du transmetteur de débit,
- le niveau de cuve et la pression hydrostatique,
- des défauts d'instructeur déterministes.

Il ne prétend pas à la fidélité pour la thermodynamique LNG cryogénique, le transfert de chaleur du confinement à membrane, la génération/reliquéfaction BOG, les vraies courbes de pompe à cargo, les calculs de surge, la dynamique des bras de chargement du terminal ni la chronométrie ESD certifiée.

## Power Management

Le modèle PMS est un bus AC simplifié à deux générateurs avec :

- le run-up du prime mover,
- l'état de préparation du générateur,
- l'état du disjoncteur,
- trois groupes de charge,
- une réponse simplifiée gouverneur/puissance,
- l'inertie et l'amortissement de fréquence,
- le calcul de réserve,
- un délestage de charge progressif,
- des défauts de trip de générateur déterministes.

Il enseigne :

```text
generation capacity
↔ load demand
↔ frequency
↔ reserve
↔ breaker state
↔ load shedding
```

Il ne modélise pas le courant de court-circuit, les courbes de relais, l'AVR/excitation dans le détail, la logique complète de synchronisation d'angle de phase, les études harmoniques ni les algorithmes PMS marins propriétaires.

## Propulsion

Le modèle de propulsion comprend :

- la permissive de pré-lubrification,
- l'activation du moteur,
- la commande de carburant,
- la commande de pas,
- l'inertie de l'arbre,
- la charge de l'hélice dépendante de la vitesse,
- la pression d'huile de lubrification,
- la température du fluide de refroidissement,
- la réponse à la vitesse du navire,
- la panne déterministe de la pompe de lubrification,
- une dégradation déterministe du refroidissement avec un trip atteignable vérifié statiquement.

Le coefficient de défaut de refroidissement est une calibration pédagogique transparente, pas une mesure du constructeur ou du navire. Le [registre d'atteignabilité](../09-research/propulsion-cooling-reachability.md)
dérive les bornes d'état stable sain et dégradé et indique ce que la démo
prouve et ne prouve pas.

Il ne reproduit pas un contrôleur de moteur MAN, WinGD ou Wärtsilä spécifique et ne modélise pas la combustion dans les cylindres, la dynamique du turbocompresseur, l'admission de gaz, la vibration torsionnelle de l'arbre, la dynamique détaillée des servos CPP ni une courbe de résistance de coque validée.

## Défauts

Les entrées de défaut sont des commandes explicites de l'instructeur et ne sont jamais aléatoires :

```text
faultPumpFail
faultFlowPathBlocked
faultValveStuck
faultGen1Trip
faultGen2Trip
faultLubePumpFail
faultCoolingFail
```

Le lab ne doit jamais activer un défaut simplement parce qu'un registre non initialisé a une interprétation non neutre.

## Philosophie des sources

Une source marine soutient le *concept de système réel*.

Une équation logicielle implémente le *modèle pédagogique*.

La documentation garde ces énoncés séparés.

## Méthode d'intégration FMI

Le dépôt exporte des FMU FMI 2.0 Co-Simulation en utilisant le chemin Co-Simulation standard d'OpenModelica et les fait avancer avec un intervalle de communication de 50 ms.

Les modèles sont volontairement maintenus à un ordre assez bas pour que le chemin d'intégration portable par défaut soit préféré à l'ajout d'une dépendance runtime CVODE à chaque FMU. Si un sous-système futur devient numériquement raide ou nécessite un solveur de plus haute fidélité, ce choix doit être validé et documenté plutôt que changé silencieusement.
