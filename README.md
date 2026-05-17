# Taiwan Workplace Transparency

Taiwan Workplace Transparency is a new Taiwan-focused workplace transparency platform inspired by Glassdoor, but adapted for Taiwan's job market, legal environment, and job seeker pain points.

The product should help job seekers evaluate companies before applying, interviewing, or accepting offers. It must be a structured career decision database, not a blacklist, anonymous gossip board, or defamation platform.

## Product Priorities

1. Job seekers come first.
2. Basic company risk information should remain accessible.
3. Workplace information should be structured, comparable, and useful.
4. Review quality matters more than review volume.
5. Privacy protection and moderation safety are core product features.
6. Companies may respond, but they must not be able to pay to remove negative lawful reviews.

## Initial Architecture Plan

The first implementation should use a modern full-stack web architecture:

- Python 3.12+.
- Django 5.2 LTS as the main full-stack web framework.
- PostgreSQL as the production database.
- Django ORM for persisted data and migrations.
- Django Admin for the first moderation dashboard.
- Django templates for server-rendered pages.
- HTMX for focused interactivity without a separate frontend app.
- Tailwind CSS for styling.
- Django forms and model validation for input validation.
- Separate moderation logic from views, templates, forms, and admin display code.
- pytest or Django TestCase for moderation, validation, and data model tests.
- Ruff for linting and formatting.
- Playwright later for end-to-end review submission and moderation flows when browser workflows exist.

Do not implement the full app yet. The first code milestone should focus on data shape, validation, and moderation rules before visual polish.

## Documentation Map

- [PRODUCT.md](PRODUCT.md): product vision, users, MVP features, and non-goals.
- [RISK_POLICY.md](RISK_POLICY.md): prohibited content, safer wording, reports, responses, and audit trail.
- [MODERATION_POLICY.md](MODERATION_POLICY.md): moderation states, required checks, and decision rules.
- [docs/mvp_scope.md](docs/mvp_scope.md): MVP scope and first implementation milestone.
- [docs/data_model.md](docs/data_model.md): proposed entities, relationships, and invariants.
- [docs/review_flow.md](docs/review_flow.md): submission, moderation, reporting, and company response flows.
- [docs/development_roadmap.md](docs/development_roadmap.md): working checklist for Django MVP development and commit reviews.

## Development

This repository was initialized with `uv`. The intended product architecture is a Python Django application, but the Django project has not been scaffolded yet. Before running Django commands, check whether `manage.py` exists and inspect `pyproject.toml`.

Current project check:

```powershell
uv sync
```

Future Django commands, after scaffolding:

```powershell
uv run python manage.py check
uv run python manage.py runserver
uv run python manage.py test
uv run pytest
uv run ruff check .
```
