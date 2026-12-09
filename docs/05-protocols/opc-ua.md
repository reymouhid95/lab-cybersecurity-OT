# OPC UA

## Visite visuelle

Utilise la présentation de l'architecture OPC UA de l'OPC Foundation : https://opcfoundation.org/about/opc-technologies/opc-ua/

Puis parcours le serveur OpenPLC en cours d'exécution. Le visuel pédagogique, c'est l'espace d'adresses en direct : NodeId, namespace, DataType, valeur, status/Quality et horodatage — pas un pipeline décoratif.

OpenPLC Runtime inclut un plugin OPC UA et la documentation publique actuelle décrit la prise en charge des variables côté serveur, de l'authentification, des profils de sécurité et de la synchronisation des valeurs du PLC.

## Concepts clés

### Espace d'adresses
Le modèle d'information hiérarchique exposé par le serveur.

### Nœud
Un objet ou une variable dans l'espace d'adresses.

### NodeId
L'identifiant d'un nœud.

### Namespace
Un mécanisme pour éviter les collisions de noms.

### Type de données
Exemples :
- Boolean
- Int16
- Float
- String

### Quality / status
Une valeur OPC UA est plus qu'un nombre. Le status indique au consommateur si les données sont dignes de confiance.

### Timestamp
Une valeur peut inclure des informations de temporisation source/serveur.

## Sécurité

OPC UA peut utiliser :
- les certificats,
- le nom d'utilisateur/mot de passe,
- les politiques de sécurité,
- la signature,
- le chiffrement.

Le lab pédagogique doit progresser d'une connectivité simple vers une confiance basée sur les certificats, plutôt que de laisser le serveur en permanence dans le mode le moins sûr.


## Flux de travail d'observation pratique

### 1 — Parcourir le serveur

Après le déploiement du projet OpenPLC, utilise un navigateur/client OPC UA pour inspecter le serveur réel.

À noter :

```text
Endpoint
Security policy
Security mode
Namespace
NodeId
DataType
Current Value
Status / Quality
Timestamp
```

Ne considère pas les noms d'exemple dans `historian/telegraf.conf` comme mis en service tant qu'ils ne correspondent pas au serveur déployé.

### 2 — Comparer l'état du contrôleur et celui d'OPC UA

Sélectionne un point, par exemple le débit.

Vérifie :

```text
PLC online value
=
OPC UA value
```

S'ils diffèrent, arrête-toi et identifie quel mapping est faux avant de démarrer le historian.

### 3 — Observer la session réseau

Capture le conduit PLC/historian :

```bash
./labctl capture cargo opcua
```

Cela démarre un sidecar de capture de paquets qui **partage le namespace réseau du PLC Cargo**. Ce détail importe : un conteneur normal attaché au même bridge Docker ne serait pas un TAP passif fiable pour le trafic unicast entre autres conteneurs.

Ouvre la capture dans Wireshark et identifie la conversation OPC UA sur TCP.

### 4 — Test du historian

Démarre Telegraf uniquement après la vérification des NodeId.

Puis arrête OpenPLC temporairement.

Attendu :

```text
no fresh OPC UA samples
→ historian gap / stale trend
→ no substitute process values
```

Le comportement de panne fait partie de la leçon.

## Exemple résolu — découvre, ne devine pas

1. Déploie le projet PLC Cargo.
2. Parcours son serveur OPC UA en direct.
3. Trouve le nœud `Flow_m3h` par BrowseName.
4. Note NodeId, namespace, DataType, Status/Quality et horodatages.
5. Génère le plan de liaison historian vérifié.
6. Arrête le chemin OPC UA côté opérations et prouve que les échantillons frais du historian s'arrêtent alors que le conduit de contrôle Modbus du Cargo reste disponible.

La leçon importante : un nombre sans provenance, sans qualité et sans fraîcheur n'est pas une preuve de supervision suffisante.

## Ré-explication en 60 secondes

Explique pourquoi OPC UA est plus que « Modbus avec de la sécurité » : il fournit la découverte, un espace d'adresses/modèle d'information, des nœuds typés, des services, des abonnements/événements et des mécanismes de sécurité.

## À retenir

**OPC UA publie un modèle d'information, pas seulement des numéros de registre.** Garde NodeId, type, status/Quality et temps ensemble.

## Explique-le en 60 secondes

Explique pourquoi la découverte en direct doit avoir lieu avant de configurer le historian.
