# Propulsion et machinerie — Permissions, dynamique d'arbre et état protecteur

## Visite visuelle

Utilise une référence réelle de commande de moteur marin avant le modèle pédagogique. Le matériel système de commande/moteur de Wärtsilä sert de référence système ; tes traces OpenPLC/FUXA réelles sont la preuve visuelle exécutable. N'interprète pas le modèle Modelica comme un jumeau numérique WinGD/MAN/Wärtsilä.

Le profil de navire par défaut utilise un **modèle pédagogique de propulsion principale mécanique**. La puissance de l'arbre principal n'est pas faussement placée sur le bus PMS électrique ; seule la demande électrique des auxiliaires de machinerie est couplée au PMS.

## Pourquoi construire ce module ?

Un exercice de cybersécurité de propulsion est faible s'il se limite à écrire `RPM = 80` dans un tableau de bord.

Le module relie plutôt :

```text
auxiliary electrical power
→ pre-lube
→ lube pressure
→ engine enable permissive
→ fuel command
→ engine torque
→ shaft acceleration
→ propeller load
→ vessel-speed response
→ thermal/protective conditions
```

## Référence système réelle

Les systèmes réels de commande de moteur marin surveillent/commandent des concepts tels que démarrage/arrêt, vitesse/charge du moteur et conditions de protection incluant la lubrification et le refroidissement. Les méthaniers réels peuvent utiliser des architectures de moteur principal et de propulsion différentes.

Le modèle logiciel est neutre vis-à-vis des fournisseurs et ne prétend pas reproduire un contrôleur propriétaire MAN, WinGD, Wärtsilä ou d'entraînement de propulsion.

## Dépendance de pré-lubrification

Avant que le moteur ne tourne, le modèle exige la disponibilité électrique auxiliaire pour la pompe de pré-lubrification :

```text
PMS bus available
      ↓
pre-lube command
      ↓
lube pressure rises
      ↓
engine enable permitted
```

Une fois le moteur en rotation, le modèle pédagogique ajoute une contribution de lubrification principale entraînée par le moteur.

Cela crée une distinction inter-systèmes utile :

- la perte du bus PMS peut bloquer le **démarrage/la pré-lubrification**,
- mais le modèle à profil mécanique sélectionné ne fait pas semblant que l'arbre en fonctionnement est lui-même une charge électrique.

## Dynamique d'arbre

La relation mécanique simplifiée est :

```text
J dω/dt = engine torque - propeller load torque - friction
```

Le couple du moteur dépend de la commande de carburant, de l'état d'autorisation du moteur, de la permission de lubrification et de la vitesse.

La charge de l'hélice augmente fortement avec la vitesse de l'arbre et le pas :

```text
Tprop ∝ pitch × ω²
```

Le résultat est une vitesse d'équilibre plutôt qu'un tag RPM arbitraire.

## Refroidissement et état de machinerie

La température du coolant suit la charge moteur modélisée avec une constante de temps plus lente. La pression de lubrification suit l'état de pré-lubrification/fonctionnement du moteur et peut être mise en panne volontairement par une panne d'instructeur.

Les sorties de protection incluent :

- la pression de lubrification basse,
- la température de coolant élevée,
- le survitesse.

## Séquence PLC

Le PLC pédagogique doit rendre l'ordre causal évident :

```text
Propulsion enable request
      ↓
pre-lube command
      ↓
pressure permissive
      ↓
engine enable
      ↓
fuel / pitch control
```

Si une condition de protection devient active, l'autorisation carburant/moteur est retirée à travers le chemin de commande pédagogique.

## Mise en service avant PLC

Exécute :

```bash
./labctl build
./labctl demo propulsion
```

Observe :

1. la commande de pré-lubrification,
2. la montée de pression de lubrification,
3. l'autorisation du moteur,
4. la commande de carburant et de pas,
5. l'accélération en RPM du moteur,
6. le couple de l'hélice,
7. les kW des auxiliaires de machinerie,
8. la réponse du coolant,
9. la réponse de vitesse du navire.

Capture :

```bash
./labctl capture propulsion modbus
```

Compare ensuite les valeurs des paquets avec `docs/08-reference/generated-io-map.md`.

## Investigation de panne

Les pannes d'instructeur `faultLubePumpFail` et `faultCoolingFail` n'apparaissent pas au hasard. Exécute délibérément l'un des exercices d'atteignabilité avant PLC :

```bash
./labctl demo propulsion-lube
./labctl demo propulsion-cooling
```

Pour la perte de lubrification, investigue :

```text
fault command
→ lube-pressure decay
→ low-lube condition
→ PLC protective response
→ RPM/load response
→ alarm chronology
```

La leçon n'est pas seulement « une alarme est apparue » ; il s'agit d'expliquer chaque transition sur une seule chronologie.

Pour la détérioration du refroidissement, investigue :

```text
sustained load
→ faultCoolingFail at instructor coil 21
→ coolant-temperature rise
→ highCoolantTemp
→ PLC trip on the commissioned control path
```

La démo de refroidissement écrit `evidence/live/propulsion/pre-plc-cooling-timeline.jsonl`
et échoue si le seuil n'est pas atteint. Elle contourne volontairement OpenPLC,
donc elle prouve l'atteignabilité processus/E/S mais pas l'action protectrice finale
`engineEnable=false`. L'exécution enregistrée `EXP-PROP-COOLING-FAULT` doit répéter
l'intervention à travers le chemin PLC mis en service et conserver la preuve
complète de l'évaluateur.

## Limites explicites

Le modèle ne représente pas :

- les cylindres/la combustion individuels,
- la dynamique du turbocompresseur,
- l'admission de gaz détaillée,
- la vibration de torsion,
- les internes de l'actionneur hydraulique à pas variable,
- les courbes de performance réelles de l'hélice/coque,
- un système de sécurité moteur de constructeur.
