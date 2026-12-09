# Référence d'automatisation marine

Le projet n'invente pas son architecture de navire à partir d'un diagramme d'usine générique.

## Kongsberg K-Chief

Le matériel public de Kongsberg décrit K-Chief 600 comme un système d'automatisation marine distribué prenant en charge des fonctions notamment :

- l'alarme et la surveillance,
- le contrôle auxiliaire,
- la gestion de l'énergie,
- le contrôle de propulsion,
- l'automatisation de ballast,
- le contrôle et la surveillance du cargo,
- le HVAC,
- les systèmes incendie.

Kongsberg décrit aussi des modules standard communiquant par des bus/réseaux de process doublement redondants. Les listes publiques de matériel incluent des panneaux opérateur, des contrôleurs de segment, des I/O analogiques/numériques distants et des passerelles CAN/Ethernet.

Cela nous apprend plusieurs vérités utiles :

1. l'automatisation marine est distribuée,
2. les I/O distantes sont normales,
3. Ethernet n'est pas le seul support de communication,
4. CAN et les interfaces série/fournisseur peuvent coexister avec les réseaux IP,
5. les stations opérateur sont séparées de l'acquisition terrain,
6. l'homologation de type et les exigences de classe comptent.

## Preuves actuelles de cyber-résilience

Kongsberg possède des certificats de classe actuels listant les systèmes K-Chief/K-Safe/AutoChief avec IACS UR E27.

Le lab utilise cela comme point de réflexion sur l'architecture, pas comme une affirmation selon laquelle notre pile logicielle est équivalente.
