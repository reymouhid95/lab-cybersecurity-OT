# Mise en service pré-PLC

Avant de configurer OpenPLC, prouve que chaque modèle de processus et chaque point de terminaison Modbus E/S se comportent de manière causale.

C'est l'équivalent logiciel de la mise en service des E/S de terrain avant de faire confiance à un programme de contrôleur.

## Frontière importante

Le client de mise en service écrit directement dans le point de terminaison E/S logiciel :

```text
commissioning client
→ Modbus TCP
→ software remote I/O
→ physics model
```

Il contourne délibérément OpenPLC.

Utilise ceci uniquement pour vérifier le processus, le contrat E/S et le chemin du protocole. Les exercices de bout en bout finaux doivent passer par le PLC.

## Cargo

Terminal 1 :

```bash
./labctl build
./labctl capture cargo modbus
```

Terminal 2 :

```bash
./labctl demo cargo
```

Observe le déplacement de la vanne, la montée en charge de la pompe, la réponse du débit mesuré, la baisse du niveau source et la hausse du niveau de destination.

## Power Management

```bash
./labctl demo pms
```

Observe la montée en charge du générateur 1, la fermeture du premier disjoncteur, les paliers de charge, la réduction de la réserve, la montée en charge du générateur 2, le permissif de synchronisation et la fermeture du second disjoncteur.

## Propulsion

```bash
./labctl demo propulsion
```

Observe la pression de pré-lubrification, l'activation du moteur, l'accélération des RPM, la charge de l'arbre, la réponse du liquide de refroidissement et la réponse de la vitesse du navire.

## Pourquoi cette étape existe

Si le comportement processus/E/S est faux, déboguer d'abord le PLC fait perdre du temps.

La séquence d'ingénierie est :

```text
process model
→ I/O mapping
→ protocol
→ PLC
→ HMI/historian
→ alarms
```
