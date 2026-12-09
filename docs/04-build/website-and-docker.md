# Livraison du site web et de Docker

Publie le **cours**, pas ton réseau de commande en direct. Ce projet comporte trois
interfaces différentes avec des frontières de confiance différentes :

| Livraison | Public | Contenu |
|---|---|---|
| Site web MkDocs statique | Lecteurs et apprenants publics | Cours, références, suivi de pratique en local uniquement |
| Conteneur de cours autonome | Lecteurs auto-hébergés | Le même site web statique, servi par nginx non privilégié |
| Laboratoire Compose privé | Ingénieurs locaux autorisés | Modèles de processus, PLC, E/S logicielles, FUXA, historian et outils de preuve |

Le Learning Portal à l'intérieur de la pile OT est une interface d'enseignement
d'exécution distincte. Ce n'est pas le site de documentation public. Le conteneur
de cours ne contient ni montage de lab, ni identifiants, ni réseau OT partagé, ni
reverse proxy d'API.

## Consulter le site web avec Docker

Depuis un checkout avec Docker Compose v2 et un accès au démon :

```bash
./labctl docs up
```

Ouvre **http://127.0.0.1:8088**. Cette commande n'a pas besoin de `.env` et ne
démarre pas le lab à 26 services. Elle utilise un projet Compose séparé et un
fichier autonome explicite. Le démarrage attend le healthcheck du cours. Arrête
uniquement ce projet avec :

```bash
./labctl docs down
```

Ne **combine pas** `compose.docs.yml` avec `docker-compose.yml` ; ce n'est pas un
overlay de lab. La pile privée reste Docker Compose v2 plus systemd sur
Linux.

## Construire un site statique sans Docker

Avec les exigences de documentation installées dans ton environnement virtuel actif :

```bash
./labctl docs build
```

Le répertoire `site/` généré est l'artefact public déployable. Déploie **uniquement
ce répertoire** sur un hébergement statique. Ne téléverse ni le dépôt, ni `.env`,
ni l'état FUXA, ni les captures de paquets brutes, ni les sauvegardes, ni les
preuves de mise en service. Le cours statique n'a ni API serveur, ni analytiques,
ni exigence de compte. La progression de pratique est auto-déclarée, stockée dans le
navigateur du lecteur et exportable en fichier JSON local. Effacer les données du
navigateur supprime cette progression locale à l'appareil.

Le script d'apprentissage résout les ressources et les liens de chapitres par
rapport à la racine du site déployé, y compris un sous-chemin de dépôt. La
recherche MkDocs et les polices locales ne nécessitent pas de service de polices
tiers ; les liens de référence externes nécessitent toujours un accès réseau et ne
sont pas embarqués en tant que ressources sous licence locale.

## Frontière du conteneur et provenance

La construction multi-étapes ne copie que les entrées de construction publiques. Un
fichier d'exclusion spécifique au Dockerfile exclut les autres contenus du dépôt et
les artefacts privés courants. L'image finale ne contient que les pages de cours
construites et la configuration nginx, s'exécute sous UID/GID 101, abandonne les
capacités Linux sous Compose, possède un système de fichiers racine en lecture seule
et utilise un stockage temporaire en mémoire. Son healthcheck prouve que le serveur
de cours répond, **pas que le lab OT est mis en service**.

Le cours utilise la famille de construction Python 3.12 existante et l'exigence
MkDocs directe épinglée. La tag d'image du serveur statique `nginx:1.30.4-alpine` a
été choisie dans la [liste officielle des images](https://hub.docker.com/_/nginx).
Les tags d'image et les dépendances Python transitives ne sont pas des digests
immutables ; enregistre les digests d'image résolus et les inventaires de
dépendances avec une construction de release réelle. Ne revendique pas une
reproductibilité bit à bit à partir d'un simple tag de version.

Pour un hébergement Internet, utilise un hébergeur statique managé ou un reverse
proxy TLS administré séparément qui ne sert **que le cours**. Garde le lien
d'écoute (binding) local par défaut. Le changer pour toutes les interfaces ne
constitue pas une revue de sécurité. Ne mets jamais en reverse proxy les points
d'entrée PLC, FUXA, Grafana, InfluxDB ou de commande de processus vers le site
public du cours.

## Checklist de publication

- Exécute la revue des sources, le contrôle du contrat d'apprentissage et la construction MkDocs stricte.
- Exécute le job CI du conteneur de cours et vérifie les routes de santé, de chapitres et de ressources.
- Révise les autorisations d'attribution/réutilisation et toute capture d'écran avant publication.
- Enregistre le commit source, le digest de l'image et les tests réellement exécutés.
- Indique séparément si le lab privé a passé les Gates A–G.
- Conserve une construction/image statique précédente pour le retour arrière ; ne remets pas à zéro les volumes du lab privé.

Cette mise à niveau prépare une construction de conteneur et de site statique. Elle
ne crée pas elle-même un site hébergé, ne publie pas une image de registre et ne
promeut pas une release stable du lab.

Références d'implémentation : [contextes de construction et fichiers d'exclusion Docker](https://docs.docker.com/build/concepts/context/)
et [configuration de MkDocs](https://www.mkdocs.org/user-guide/configuration/).
