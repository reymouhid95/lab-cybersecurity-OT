# Commence ici

Ce projet est un **cours, un lab, un carnet de recherche et un build
d'ingénierie reproductible**.

> **Quelle pile tourne aujourd'hui ?** `docker-compose.yml` contient les deux
> piles : le lab M2 OT (OpenPLC, OPC UA, MQTT, Zeek, HMI) démarre avec
> `./scripts/start.sh`, tandis que les services du navire sont derrière le
> profil `vessel` et démarrent avec `./labctl up`. Lance
> `docker compose config --services` pour voir ce que ton checkout démarre par
> défaut.

Utilise le [parcours d'apprentissage](00-learning/learning-journey.md) pour les
prérequis, les points d'étape de pratique et une prochaine étape recommandée.
Utilise le [premier lancement sûr](04-build/first-run.md) quand tu es prêt à
mettre en service Docker.

Ne commence pas par les captures de paquets.

Commence par comprendre ce que le processus est censé faire.

## La question centrale

> Si un ingénieur voit un paquet réseau ou une alarme, peut-il le tracer jusqu'à sa signification physique ou opérationnelle ?

Pour Cargo, le tracer devrait ressembler à :

```text
Operator intent
    ↓
PLC logic
    ↓
Modbus command
    ↓
I/O state
    ↓
process equation
    ↓
flow / level / pressure response
    ↓
feedback
    ↓
OPC UA
    ↓
historian
    ↓
security evidence
```

## Qu'est-ce qui compte comme point de données valide dans le lab logiciel ?

Chaque valeur doit avoir une provenance définie.

Exemple :

```text
Cargo.Flow_m3h
```

doit être traçable jusqu'à :

```text
OpenModelica equation
→ FMU output
→ virtual I/O input register
→ PLC variable
→ OPC UA node
→ historian field
```

Rien ne devrait apparaître dans Grafana simplement parce que cela « a l'air
réaliste. »

## Ordre d'apprentissage

### 1. Navire
Comprends Cargo, PMS, propulsion, sécurité, passerelle, génie et relations
navire/terre.

### 2. Fondations OT
Comprends le cycle de balayage du PLC, le capteur, l'actionneur, la commande, le
retour, l'interverrouillage, l'alarme et le déclenchement.

### 3. Architecture
Comprends les zones, les conduits, les interfaces et les frontières de confiance.

### 4. Physique du processus
Comprends comment l'état du processus Cargo évolue.

### 5. PLC
Écris la logique de contrôle et mappe les E/S.

### 6. Protocoles
Inspecte Modbus, OPC UA et les données de navigation au niveau des messages.

### 7. Opérations
Vérifie la séquence normale de déchargement du navire du modèle.

### 8. Cybersécurité
Enquête sur les incohérences et les comportements non autorisés du chemin de
contrôle.

### 9. Mapping maritime
Compare le modèle d'apprentissage avec les références d'automatisation
maritime publiques.

## Définition de « terminé » pour chaque chapitre

Tu devrais pouvoir expliquer le chapitre à un autre ingénieur **sans lire la
page**.

## Une fois que Cargo fonctionne

Continue dans cet ordre :

1. mets en service l'HMI opérateur et la philosophie des alarmes,
2. lance les labs de paquets,
3. construis le module Power Management,
4. construis le module Propulsion & Machinery,
5. lance les cas de dépannage qui exigent des preuves multi-couches.

La compétence visée n'est pas « Docker démarré. » C'est la capacité à expliquer
une transition d'état de l'équation du modèle au paquet jusqu'à la conséquence
pour l'opérateur.
