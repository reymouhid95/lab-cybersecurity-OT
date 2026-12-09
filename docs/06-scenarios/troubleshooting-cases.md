# Cas de dépannage

Ces cas sont conçus pour forcer un raisonnement guidé par les preuves.

## Cas 1 — Commande de pompe mais aucun débit

**Symptômes**
- commande de pompe vraie,
- retour de pompe vrai ou ambigu,
- débit mesuré proche de zéro.

**Couches possibles**
- panne du modèle de pompe,
- vanne pas réellement ouverte,
- source épuisée,
- biais de mesure de débit,
- problème de mapping E/S.

**Ordre des preuves**
1. Commande PLC.
2. Écriture Modbus.
3. Retour vanne/pompe.
4. État FMU.
5. Registre d'entrée de débit.
6. Timeline historian.

## Cas 2 — Commande de vanne avec retour manquant

Cherche la dynamique de l'actionneur face à la panne de vanne coincée. Une vanne peut nécessiter du temps pour atteindre sa position, donc un désaccord immédiat n'est pas nécessairement une panne. Cela introduit la réflexion sur le **délai/anti-rebond d'alarme**.

## Cas 3 — La valeur de débit contredit les niveaux

Injecte un biais de capteur de débit. Les niveaux source/destination continuent selon le débit hydraulique réel tandis que le débit mesuré est biaisé.

Question :
> Quelles variables processus indépendantes peuvent révéler que la mesure est incohérente ?

## Cas 4 — Perte de générateur

Déclenche Gen 1 sous forte demande. Observe :
- la réponse en fréquence,
- les réserves,
- la séquence démarrage/fermeture de Gen 2,
- le délestage,
- la chronologie des alarmes.

## Cas 5 — Commande de disjoncteur prématurée

La commande de disjoncteur peut être vraie alors que le retour du disjoncteur reste faux tant que la disponibilité du générateur n'existe pas.

C'est l'équivalent électrique de la commande face au retour dans le Cargo.

## Cas 6 — Lubrification basse en propulsion

Fais tomber la pompe de lubrification alors que le moteur est chargé. Suis :
- la décroissance de pression,
- l'activation de l'alarme,
- le déclenchement protecteur,
- la décroissance des RPM,
- le décalage de la vitesse du navire.

## Cas 7 — Historian devient périmé

Arrête la source OPC UA ou Telegraf. Le contrôle du processus continue tandis que la visibilité historique s'arrête.

Question :
> S'agit-il d'une panne de processus ou d'une panne d'observabilité ?

## Cas 8 — Source Modbus inattendue

Capture une requête Modbus provenant d'un client qui n'est pas l'adresse PLC attendue.

Cette détection est pertinente sur le plan cyber parce qu'elle viole le conduit attendu, mais tu valides quand même si l'état du processus a changé.
