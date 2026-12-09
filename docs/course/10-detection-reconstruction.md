# 10 — Détection et reconstitution d'incident

## Pourquoi c'est important

Le but n'est pas de générer plus d'alertes. Le but est de reconstituer **ce qui s'est passé, où, quand et pourquoi c'était important pour le processus**.

## Visite visuelle — utilise de vraies preuves

Les visuels de ce chapitre sont générés par le lab en cours d'exécution :

- le décodage de transaction Wireshark,
- les journaux de connexion et Modbus de Zeek,
- la chronologie du processus,
- l'état du PLC,
- la chronologie des alarmes,
- la tendance du historian.

Référence Zeek : https://docs.zeek.org/en/lts/logs/modbus.html

Base de recherche : Müller, Ziras & Heussen (2022) ont constaté une amélioration de la détection et de la classification lorsque les données de processus physique étaient intégrées aux données réseau dans une évaluation ICS. DOI : https://doi.org/10.1109/SmartGridComm52983.2022.9961010

## Accroche mémoire

```text
NETWORK = WHO / WHAT MESSAGE
PROCESS = DID IT MAKE SENSE
CONTROL = WHY IT WAS ALLOWED
TIMELINE = WHAT CAME FIRST
```

## Exemple résolu A — source Modbus inattendue

La politique réseau définit la seule source Cargo PLC→I/O attendue. Les preuves Zeek montrent un second client. Le classificateur peut objectivement étiqueter cette source comme extérieure à la vérité terrain.

C'est un constat d'**origine réseau**.

## Exemple résolu B — biais de capteur

Les commandes et les adresses sources sont normales, mais le débit mesuré contredit une estimation du bilan de masse déduite de l'évolution de l'inventaire en cuve.

C'est un constat d'**intégrité du processus**.

Les deux détections répondent à des questions différentes.

## Méthode d'investigation complète

```text
Establish operational state
→ preserve packets/logs
→ compare command/output/feedback/measurement
→ identify first abnormal event
→ correlate alarm/history
→ classify affected conduit/process
→ contain safely
→ restore known configuration/state
→ explain evidence and limitations
```

## Métriques d'expérience

Selon le scénario, la couche de recherche peut mesurer :

- la latence de détection,
- le temps de réponse du processus,
- la précision de l'ordre des événements,
- l'exhaustivité de la reconstitution intercouches,
- l'erreur résiduelle,
- les nombres de faux positifs et de faux négatifs pour une règle définie.

Une métrique n'est pas rapportée tant que son calcul et ses preuves ne sont pas conservés.

## Action de laboratoire

```bash
./labctl new-run EXP-UNEXPECTED-MODBUS-SOURCE
# collect evidence
./labctl evaluate <run-directory>
```

Puis répète avec `EXP-CARGO-SENSOR-BIAS` et compare quelle source de preuve a été décisive.

## Explique-le en 60 secondes

Pourquoi des preuves conscientes du processus peuvent-elles améliorer l'analyse de cause racine même lorsqu'un IDS réseau a déjà détecté un trafic inhabituel ?

## Pour aller plus loin

- [Ingénierie de la détection](../07-security/detection-engineering.md)
- [Déroulé d'incident](../07-security/incident-walkthrough.md)
- [Cadre de recherche](../09-research/research-framework.md)
- [Cahier de preuves intercouches](../06-scenarios/cross-layer-evidence-workbook.md)
