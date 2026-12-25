# Étape 1 : industrialisation

## Objectif

Chaque push sur `main` doit tester l'application, construire son image, la scanner et la publier.

## Ce que j'ai construit

```mermaid
flowchart LR
    A[Push / PR] --> B[Tests avec PostgreSQL]
    B --> C[Build de l'image]
    C --> D[Scan Trivy]
    D -->|push sur main| E[GHCR]
```

- `Dockerfile` : image `python:3.12-slim`, Gunicorn, utilisateur non root.
- `docker-compose.yml` : Django et PostgreSQL 17 avec healthcheck.
- `.github/workflows/ci.yml` : jobs `test` puis `image`.

## Comment le reproduire

```bash
cp .env.example .env
docker compose up -d --build
docker compose exec web python manage.py migrate
docker compose exec web python manage.py test
curl http://127.0.0.1:8000/healthz/
```

## Preuves

- [ ] Capture du pipeline vert : `captures/01-pipeline.png`
- [ ] Capture du rapport Trivy : `captures/01-trivy.png`
- [ ] Capture de l'image publiée sur GHCR : `captures/01-ghcr.png`

Rapport Trivy du 25/12/2026 : 0 vulnérabilité CRITICAL ou HIGH corrigeable.

## Problème rencontré

**Symptôme :** les tests échouaient en CI avec `could not translate host name "db"`.

**Cause :** `settings.py` lisait `POSTGRES_HOST`, mais la CI définissait `DB_HOST`. La valeur par défaut `db`, valable seulement dans Compose, était donc utilisée.

**Solution :** définir `POSTGRES_HOST` dans la CI et dans Compose.

## Choix techniques

- **`trivy-action` épinglée par SHA** : un tag peut être déplacé, comme lors de l'attaque de mars 2026.
- **Image taguée avec le SHA du commit** : chaque image est traçable, ce qui facilite le rollback.
- **`packages: write` limité au job `image`** : principe du moindre privilège.

## Ce que je ferais ensuite

- Utiliser un build multi-stage si l'image doit être allégée.
- Activer Dependabot pour suivre les versions des actions et des dépendances.