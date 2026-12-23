# Gestion de tâches : du code à la production

Application de gestion de tâches en Django, support d'un parcours DevOps de bout en bout :
CI/CD, Infrastructure as Code, Kubernetes, GitOps et observabilité.

## Fonctionnalités visées

- [ ] Inscription et connexion
- [ ] Créer, modifier et supprimer une tâche
- [ ] Statut (à faire, en cours, terminée) et échéance
- [ ] Chaque utilisateur ne voit que ses tâches
- [ ] Endpoint de santé `GET /healthz/` (application et base de données)

## Stack

| Domaine | Outils |
|---|---|
| Application | Django, PostgreSQL |
| Conteneurs | Docker, Docker Compose |
| CI/CD et sécurité | GitHub Actions, Trivy |
| Infrastructure | Terraform, Ansible, AWS |
| Orchestration | Kubernetes (kind), Helm, Argo CD |
| Observabilité | Prometheus, Grafana, Alertmanager |

## Avancement

| Étape | Contenu | Statut |
|---|---|---|
| 0 | Application, tests, documentation de base | 🚧 En cours |
| 1 | Docker et CI/CD | ⏳ À venir |
| 2 | Infrastructure as Code sur AWS | ⏳ À venir |
| 3 | Kubernetes et GitOps | ⏳ À venir |
| 4 | Supervision, sauvegardes, restauration | ⏳ À venir |

## Lancer le projet en local

Prérequis : Python 3.12 ou plus, PostgreSQL.

```bash
git clone <url-du-depot>
cd <nom-du-depot>
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env      # puis renseigner les valeurs
python manage.py migrate
python manage.py runserver
```

## Tests

```bash
python manage.py test
```

## Structure prévue

```
config/      # réglages Django
apps/        # applications métier (users, tasks)
docs/        # journal de chaque étape, décisions, captures
```

## Auteur

Mouhamed, Guindima Tech