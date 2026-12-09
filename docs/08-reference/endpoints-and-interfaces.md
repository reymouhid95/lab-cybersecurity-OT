# Points de terminaison et interfaces

Cette page répond à une question simple de mise en service : **qui parle à qui, et pourquoi ?**

## Services exposés à l'hôte

| Service | Point de terminaison hôte | But |
|---|---|---|
| Learning Portal | `http://127.0.0.1:8500` | pédagogie/explicabilité en lecture seule |
| FUXA | `http://127.0.0.1:1881` | ingénierie/runtime HMI opérateur |
| Alarm API | `http://127.0.0.1:8400` | chronique d'alarmes pédagogique |
| Processus Cargo | `http://127.0.0.1:8100` | état/contrat du processus |
| Processus PMS | `http://127.0.0.1:8200` | état/contrat du processus |
| Processus Propulsion | `http://127.0.0.1:8300` | état/contrat du processus |
| Vessel Coordinator | `http://127.0.0.1:8600` | état des dépendances inter-systèmes |
| Grafana | `http://127.0.0.1:3000` | visualisation historique |
| InfluxDB | `http://127.0.0.1:8086` | base de données de séries temporelles |
| Cargo OpenPLC | `https://127.0.0.1:8443` | API d'ingénierie/déploiement |
| PMS OpenPLC | `https://127.0.0.1:8444` | API d'ingénierie/déploiement |
| Propulsion OpenPLC | `https://127.0.0.1:8445` | API d'ingénierie/déploiement |

## Interfaces I/O Modbus

| Domaine | Port hôte | Point de terminaison Compose | But |
|---|---:|---|---|
| Cargo | `5020` | `cargo-io:5020` | PLC ↔ Cargo I/O |
| PMS | `5021` | `pms-io:5021` | PLC ↔ PMS I/O |
| Propulsion | `5022` | `propulsion-io:5022` | PLC ↔ machinery I/O |

## Interfaces OPC UA

| Domaine | Port hôte | Point de terminaison du réseau opérationnel |
|---|---:|---|
| Cargo | `4840` | `openplc-cargo:4840` |
| PMS | `4841` | `openplc-pms:4840` |
| Propulsion | `4842` | `openplc-propulsion:4840` |

## Distinction importante

Les ports hôte exposés existent pour l'environnement d'apprentissage.

Ils ne sont **pas** une recommandation d'exposer largement des services OT sur un vrai navire. La leçon de conception de production reste la segmentation et les conduits justifiés.
