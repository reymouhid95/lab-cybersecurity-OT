# Première enquête Cargo : la mesure de débit dit-elle la vérité ?

**Objectif d'apprentissage :** utiliser la commande, le retour, le débit réel du modèle
et le débit mesuré pour distinguer un biais de transmetteur d'une panne de pompe. Termine
par un registre Modbus décodé et une courte explication appuyée sur tes observations.

Il s'agit d'un exercice d'enseignement pré-PLC. Le client de mise en service écrit
directement dans les E/S logicielles. Garde les programmes OpenPLC à l'arrêt pour
qu'ils ne puissent pas entrer en concurrence avec ces écritures. Si tes PLC sont déjà
mis en service et en cours d'exécution, utilise plutôt le
[scénario normal piloté par le contrôleur](normal-cargo-transfer.md) et les expériences
enregistrées.

## Avant de commencer

Complète l'[installation](../04-build/first-run.md) jusqu'à `./labctl build` et un
`./labctl smoke` réussi. Ouvre le Learning Portal à **http://127.0.0.1:8500**.
Utilise deux terminaux dans le même répertoire du dépôt. Ne lance pas cet exercice
pendant une expérience d'acceptation conservée ; il modifie des commandes de
processus en direct.

![Transfert Cargo et sa dépendance d'alimentation électrique](../assets/visuals/cargo-system.svg)

Le couplage de navire par défaut fournit la disponibilité électrique Cargo à partir
du PMS. Démarrer une pompe Cargo avant d'établir l'alimentation peut légitimement
produire aucun débit.

## 1. Établir l'alimentation électrique

Dans le terminal 2 :

```bash
./labctl demo pms
curl --fail --silent --show-error http://127.0.0.1:8600/state | python3 -m json.tool
```

La démo PMS démarre/connecte la production et la laisse fonctionner. Dans la
réponse du coordinateur, inspecte `links.busAvailable` et `links.cargoPowerAvailable`.
Toutes deux doivent être `true` avant l'exercice Cargo. Si elles sont à false,
inspecte l'état du PMS et les logs de service ; ne diagnostique pas encore la
pompe Cargo.

## 2. Capture avant de commander

Dans le terminal 1 :

```bash
./labctl capture cargo modbus
```

Laisse-la tourner jusqu'à ce que la commande de capture indique que tcpdump écoute.
Dans le terminal 2 :

```bash
./labctl demo cargo
```

Le script ouvre la vanne, attend quatre secondes, commande la pompe et imprime
huit échantillons de registre/retour. Il arrête ensuite la pompe et ferme la vanne.
La démo demande des actions après des attentes fixes ; elle n'exécute pas la logique
de permissivité du PLC qui dépend du retour. C'est une étape de mise en service
ultérieure.

**Cherche à voir :** la position de vanne qui monte avant le démarrage de la pompe,
le débit qui répond avec un décalage, le niveau source qui baisse et le niveau de
destination qui monte. Le changement de niveau peut être faible pendant cette courte
exécution ; compare les valeurs dans le temps plutôt que d'attendre une animation de
bac évidente.

Une fois la démo terminée, appuie sur Ctrl-C dans le terminal 1 et attends le message
de fichier enregistré. La sortie par défaut est `evidence/live/cargo/modbus.pcap`.
Préserve-le avant qu'une autre capture n'utilise ce nom de fichier par défaut.

## 3. Décoder la sortie du terminal

`IR` est une liste de valeurs de registres d'entrée dans l'ordre des adresses, en
partant de zéro. `DI` est la liste des entrées discrètes. La démo Cargo imprime sept
valeurs IR et quatre valeurs DI.

| Position imprimée | Signal | Convertir la valeur brute |
|---|---|---|
| `IR[0]` | Niveau source du navire | Diviser par 1000 → m |
| `IR[1]` | Niveau de stock réception à quai | Diviser par 1000 → m |
| `IR[2]` | Débit mesuré | Valeur brute → m³/h ; diviser par 3600 → modèle m³/s |
| `IR[3]` | Pression source | Diviser par 10 → kPa |
| `IR[4]` | Position de vanne | Diviser par 1000 → fraction ouverte |
| `IR[5]` | Vitesse de pompe | Diviser par 1000 → vitesse normalisée |
| `IR[6]` | Demande électrique agrégée de la pompe | Valeur brute → kW |
| `DI[0]`, `DI[1]` | Retours vanne ouverte et pompe en marche | États booléens |
| `DI[2]`, `DI[3]` | High-high de réception et low-low de source | Conditions protectrices/limites |

Par exemple, un `IR[2]` de **1800** signifie **1800 m³/h**, soit **0.5 m³/s**.
C'est de l'arithmétique à pratiquer ; ce n'est pas une sortie fixe attendue pour
ta exécution. La [carte E/S générée](../08-reference/generated-io-map.md) fait
autorité pour le mapping.

## Lire le paquet

Ouvre le PCAP enregistré dans Wireshark. Filtre sur `tcp.port == 5020`. Parce que
ce lab utilise un port non par défaut, utilise **Analyze → Decode As** et
sélectionne le dissecteur Modbus/TCP si Wireshark ne montre que la charge utile TCP.
Certaines versions l'appellent `MBTCP`.

![Requête et réponse FC04 construites renvoyant la valeur brute de débit 1800](../assets/visuals/modbus-flow-read.svg)

Le script Cargo lit sept registres à partir de l'adresse zéro, donc sa réponse FC04
contient normalement quatorze octets de données de registre. Le débit est le
**troisième registre**, pas la première valeur renvoyée. L'illustration ne lit que
l'adresse deux pour rendre l'arithmétique des octets plus facile à voir.

Trouve une paire requête/réponse correspondante et note :

1. L'identifiant de transaction et le Unit ID.
2. Le code de fonction, l'adresse de départ et la quantité.
3. Les deux octets du registre de débit et leur valeur entière non signée.
4. Les unités techniques obtenues à partir de la carte E/S.

Repère aussi l'écriture du registre de holding de vanne et l'écriture de la bobine
de pompe. Explique pourquoi un simple accusé de réception d'écriture réussi ne
prouve ni la course de vanne ni l'écoulement de liquide.

## 4. Comparer deux types de panne

Écris d'abord des prédictions pour les deux cas ci-dessous. Le scénario de panne
existant établit le transfert normal, ajoute un biais de capteur de +20%, l'efface,
puis simule une panne de pompe. Il étiquette les observations du terminal
`NORMAL`, `BIASED` et `PUMP-FAIL`.

Dans le terminal 1, échantillonne l'API du modèle en continu :

```bash
while true; do
  curl --fail --silent --show-error http://127.0.0.1:8100/state | python3 -m json.tool
  sleep 1
done
```

Dans le terminal 2 :

```bash
./labctl demo cargo-fault
```

| Cas | Comparer | Raisonnement |
|---|---|---|
| Transfert normal | `flow`, `flowMeasured`, registre 2, niveaux des bacs | Établis la baseline de mesure avec décalage |
| Biais de capteur de débit +20% | `flowMeasured` versus `flow` | Le débit mesuré tend vers 1.2 × le débit réel après le décalage ; le pompage réel n'est pas augmenté par ce biais |
| Panne de pompe | `pumpCmd`, `pumpSpeed`, `pumpFeedback`, les deux valeurs de débit | La commande peut rester vraie alors que la vitesse et le transfert réel chutent |

Les commandes de panne sont des entrées d'instructeur : registre de holding 20 pour
le biais et bobine 20 pour la panne de pompe. Ce ne sont pas des sorties PLC
ordinaires et cet exercice ne montre pas un attaquant qui prend l'accès. Répète-le
plus tard via l'expérience enregistrée appropriée, avec ses preuves requises et sa
frontière de revendication.

Arrête la boucle d'interrogation avec Ctrl-C après que le scénario de panne est
terminé.

## 5. Vérifier la récupération et conserver une explication

En fin d'exécution normale, la démo de panne Cargo efface ses entrées de
biais/panne de pompe, arrête la pompe et ferme la vanne. Interroge l'état Cargo et
confirme `pumpCmd=false`, `valveCommand=0`, `faultPumpFail=false` et
`flowSensorBiasPct=0`. Laisse l'état physique et le débit mesuré se stabiliser ;
ils ne se réinitialisent pas instantanément.

Si la commande a été interrompue, ne suppose pas que le nettoyage a eu lieu.
Arrête le stack d'apprentissage temporaire avec `docker compose stop`, inspecte
l'échec et établis un état connu avant de répéter. La démo PMS laisse la production
en marche ; arrêter le stack d'apprentissage termine cette session sans supprimer
ses volumes.

Écris quatre phrases : ton hypothèse initiale, l'observation qui l'a soutenue ou
réfutée, une valeur de paquet décodée et une limite de l'exercice. Tu as terminé
lorsque tu peux expliquer pourquoi une simple indication de marche ne prouve pas le
transfert. Poursuis vers la [mise en service OpenPLC](../04-build/openplc-editor-commissioning.md)
pour répéter la chaîne causale via la logique réelle du contrôleur.
