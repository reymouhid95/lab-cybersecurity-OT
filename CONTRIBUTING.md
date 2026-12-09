# Contribuer au laboratoire

## Objectif

Ce dépôt est adapté pour un cours de Master 2 Cybersécurité. Les contributions doivent conserver Docker Compose, un nombre de conteneurs explicite et documenté dans `docker-compose.yml`, aucune dépendance Cloud obligatoire et une documentation sans secret.

### Langue

- **Français** : `README.md`, `START-HERE.md`, `ARCHITECTURE.md`, `SECURITY.md`, `TROUBLESHOOTING.md`, `CHANGELOG.md`, ce fichier.
- **Anglais** : la documentation du cours publiée (`docs/**`), `DEPENDENCIES.md`, `RELEASE-READINESS.md`.
- **Code, commentaires et messages de commit** : anglais, quelle que soit la langue de la documentation.

## Branches

```bash
git switch -c feature/nom-de-la-modification
```

Ne pas modifier directement `main` lors d’une contribution isolée. Le travail M2 vit sur `main` ; la branche `cours-m2` citée dans le `CHANGELOG.md` n'existe pas dans ce dépôt.

## Vérifications

```bash
git diff
git status
docker compose config
./scripts/test.sh
```

## Python

```bash
python3 -m pip install -r requirements.txt
python3 -m pip install -r requirements-dev.txt
pytest
black --check .
flake8 .
mypy .
ruff check .
```

## Sécurité

Ne pas ajouter de mot de passe réel, clé privée réelle, certificat réel, secret Cloud, token ou adresse externe.

Ne pas ajouter de script destiné à une attaque contre un système réel ou à une utilisation en production.

## Licence

Toutes les contributions sont effectuées sous la licence MIT du dépôt.
