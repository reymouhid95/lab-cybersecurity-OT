# Mise en service OPC UA — Découvrir, vérifier, puis lier

## Règle visuelle

La figure canonique de ce chapitre est une capture d'écran du navigateur OPC UA en direct montrant le NodeId/namespace/Quality résolu, suivie de l'échantillon du historian correspondant. Utilise la page d'architecture de l'OPC Foundation uniquement comme référence du système réel : https://opcfoundation.org/about/opc-technologies/opc-ua/

Le projet ne traite **pas** volontairement les NodeIds d'exemple comme des balises mises en service.

OpenPLC Runtime expose le serveur ; le flux d'ingénierie doit découvrir l'espace d'adresses déployé et prouver le mapping avant de faire confiance à FUXA ou Telegraf.

## Pourquoi cette étape existe

Une valeur telle que :

```text
Cargo.Flow
```

soulève deux questions distinctes :

1. Le contrôleur calcule-t-il la bonne valeur ?
2. Le nœud OPC UA que tu as sélectionné est-il réellement cette valeur du contrôleur ?

Un tableau de bord peut être faux même quand le PLC est correct si le binding pointe vers le mauvais nœud.

## 1 — Déployer le projet PLC

Complète la mise en service OpenPLC Editor pour le domaine sélectionné.

Points de terminaison du runtime sur l'hôte :

| Domaine | Gestion du runtime | Port hôte OPC UA |
|---|---:|---:|
| Cargo | `https://127.0.0.1:8443` | `4840` |
| PMS | `https://127.0.0.1:8444` | `4841` |
| Propulsion | `https://127.0.0.1:8445` | `4842` |

Dans le réseau d'opérations Compose, tous les runtimes exposent OPC UA sur leur port conteneur `4840`.

## 2 — Parcourir l'espace d'adresses en direct

Cargo :

```bash
./labctl opcua cargo
```

PMS :

```bash
./labctl opcua pms
```

Propulsion :

```bash
./labctl opcua propulsion
```

L'outil utilise `asyncua` pour parcourir le **serveur en direct** et stocke :

```text
evidence/opcua/
├── cargo-opcua-discovery.json
├── cargo-opcua-discovery.md
├── pms-opcua-discovery.json
└── ...
```

Pour les variables qu'il enregistre, quand c'est disponible :

- NodeId,
- BrowseName,
- la classe de nœud,
- le type de données,
- la valeur actuelle,
- le code de statut / Quality,
- l'horodatage source,
- l'horodatage serveur.

## 3 — Comparer avec les valeurs en ligne du PLC

Choisis une valeur, par exemple le débit mesuré Cargo.

Vérifie la chaîne :

```text
PLC online variable
      ↓
OPC UA BrowseName / NodeId
      ↓
OPC UA current value
```

Ne continue pas si les sens ne concordent pas.

## 4 — Enregistrer le namespace

La sortie de découverte inclut le tableau de namespace.

C'est important parce qu'un index de namespace numérique peut changer quand la configuration du serveur change. Préserve l'identité du namespace comme preuve de mise en service.

## 5 — Configurer le historian et la HMI

Seulement après la découverte, tu dois mettre à jour :

```text
historian/telegraf.conf
```

et les bindings de périphérique et de balises OPC UA de FUXA.

## 6 — Test de panne

Arrête le runtime sélectionné :

```bash
docker compose stop openplc-cargo
```

Attendu :

- l'exploration et la lecture OPC UA échouent,
- Telegraf ne peut pas obtenir d'échantillons frais,
- la visibilité opérateur/historian devient périmée ou déconnectée,
- **aucune nouvelle valeur de processus fabriquée n'apparaît pour masquer l'interruption**.

Redémarre et prouve la récupération.

## Ce que tu as appris

La mise en service OPC UA n'est pas « le port 4840 est ouvert ». C'est prouver :

```text
controller variable
↔ information-model node
↔ status / timestamp
↔ consumer binding
```

Cette distinction devient importante tant lors du dépannage que de la réponse à incident.

## 7 — Générer un plan de binding à partir des preuves de découverte

Une fois la découverte réussie :

```bash
./labctl bind-plan cargo
```

Le résolveur compare les **BrowseNames et NodeIds découverts en direct** avec l'intention documentée des symboles PLC et refuse de choisir silencieusement quand une balise manque ou est ambiguë.

Sorties :

```text
evidence/opcua/cargo-binding-plan.json
evidence/opcua/cargo-binding-plan.md
evidence/opcua/cargo-telegraf-fragment.conf
```

Un plan n'est considéré propre que quand :

```text
missing = 0
ambiguous = 0
```

Cela crée un jalon de mise en service explicite entre le déploiement du PLC et le binding historian/HMI.
