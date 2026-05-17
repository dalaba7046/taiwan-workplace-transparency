# AGENTS.md

## Project Overview

This project is a Taiwan-focused workplace transparency platform inspired by Glassdoor, but adapted for Taiwan's job market, legal environment, and job seeker pain points.

The goal is to help job seekers evaluate companies before applying, interviewing, or accepting offers by providing structured information about interviews, salary ranges, work hours, benefits, workplace culture, and candidate warnings.

This project must not become an anonymous defamation board, gossip platform, or "bad company blacklist." The product should be designed as a structured career decision database.

## Product Principles

1. Job seekers come first.
2. Basic risk information should not be locked entirely behind paywalls.
3. Reviews should be structured, comparable, and useful.
4. Emotional venting should be discouraged.
5. Personal attacks, doxxing, unverified accusations, and trade secret leaks must be blocked or moderated.
6. Companies may respond to reviews, but they must not be able to pay to remove negative reviews.
7. The platform should build trust through transparency, moderation logs, review quality scoring, and clear policies.

## MVP Scope

Build the first version around these core entities:

- Company
- Review
- Interview Experience
- Salary Entry
- Work Condition Entry
- Company Response
- Report / Moderation Case
- User Account

The first MVP should include:

- Company search
- Company profile page
- Structured review submission
- Interview experience submission
- Salary range submission
- Work hour and benefit indicators
- Review quality score
- Basic moderation workflow
- Company response area
- Report abuse button
- Admin moderation dashboard

Do not build job posting, payment, advanced analytics, or employer branding features in the first MVP unless explicitly requested.

## Legal and Safety Constraints

The platform must reduce the risk of defamation, privacy violations, business reputation disputes, and trade secret exposure.

Never design features that encourage:

- Calling a company a scam
- Creating a "blacklist"
- Ranking "worst companies"
- Naming individual managers or employees
- Publishing private contact information
- Publishing internal documents
- Publishing screenshots of confidential emails or contracts
- Making unverified criminal or legal accusations
- Encouraging harassment or brigading

Reviews should focus on personal experience and structured facts, such as:

- Interview process
- Salary range
- Work hours
- Benefits
- Job description accuracy
- Communication quality
- Offer consistency
- Management style as experienced by the reviewer
- Advice for future candidates

## Moderation Requirements

Every user-generated review should pass through a moderation pipeline.

Required checks:

1. Personally identifiable information detection
2. Direct naming of natural persons
3. Phone numbers, emails, addresses, national IDs, Line IDs
4. Defamation-risk keywords
5. Criminal accusation keywords
6. Hate speech or harassment
7. Trade secret or confidential document leakage
8. Low-quality or empty submission detection
9. Duplicate or spam submission detection

High-risk content should be hidden from public view until reviewed.

The system should preserve:

- Original submitted content
- Sanitized public content
- Moderation status
- Moderation reason
- Reporter identity if applicable
- Timestamped audit trail

## Review Writing Rules

The product should guide users away from emotional conclusions and toward specific experiences.

Bad:

"This company is a scam. The boss is trash."

Better:

"During the interview, the salary range communicated verbally differed from the written offer. Future candidates should confirm salary, probation terms, and bonus conditions in writing."

Bad:

"The HR person named Wang is terrible."

Better:

"The HR communication was delayed, and I did not receive a result after the final interview."

## Monetization Direction

Do not monetize by making basic safety information inaccessible.

Free users should be able to see:

- Company summary
- Overall rating
- Interview difficulty summary
- Salary range summary
- Work hour summary
- Benefit summary
- Recent review trends
- Limited full review access

Paid or premium features may include:

- Advanced filtering
- Cross-company comparison
- Salary distribution analytics
- Saved company watchlist
- Job seeker dashboard
- Career decision tools

Employers may be allowed to:

- Claim company pages
- Respond to reviews
- Provide verified company information
- Publish official policies

Employers must not be allowed to:

- Pay to delete negative reviews
- Suppress lawful criticism
- Identify anonymous reviewers through normal product features

## Tech Direction

Prefer a modern full-stack web architecture.

Recommended stack:

- Python 3.13+
- Django 5.2 LTS
- PostgreSQL
- Django ORM
- Django Admin for the first moderation dashboard
- Django templates
- HTMX for focused interactivity without a separate frontend app
- Tailwind CSS
- Django forms and model validation for input validation
- pytest or Django TestCase for unit and integration tests
- Ruff for linting and formatting
- Playwright for future E2E tests when browser workflows exist

Prioritize clear data models, moderation flow, and review submission UX before visual polish.

## Code Quality

- Use Python type hints for new application code.
- Validate all user input at Django form, model, or service boundaries.
- Keep moderation logic separate from views, templates, forms, and admin display code.
- Avoid hardcoding risk keywords directly in views, templates, or forms.
- Add tests for moderation rules.
- Prefer small, composable modules.
- Write readable code over clever abstractions.

## Python Environment and Package Management

This project uses `uv` for Python environment and dependency management.

Use:

- `uv add <package>` to add runtime dependencies
- `uv add --dev <package>` to add development dependencies
- `uv sync` to install dependencies from the lockfile
- `uv run <command>` to run commands inside the project environment

Do not use:

- `pip install`
- `python -m venv`
- `poetry`
- `pipenv`
- global Python package installation

Common commands:

- Run Django server: `uv run python manage.py runserver`
- Create migrations: `uv run python manage.py makemigrations`
- Apply migrations: `uv run python manage.py migrate`
- Run tests: `uv run pytest`
- Run lint: `uv run ruff check .`
- Format code: `uv run ruff format .`

Before adding dependencies, inspect `pyproject.toml`.
After adding dependencies, keep `uv.lock` committed.

## Commands

If this is a Django project, use:

- Install dependencies: `uv sync`
- Start dev server: `uv run python manage.py runserver`
- Run Django system checks: `uv run python manage.py check`
- Run tests: `uv run python manage.py test`
- Run pytest when configured: `uv run pytest`
- Run Ruff when configured: `uv run ruff check .`

If commands are missing, inspect `pyproject.toml` and check whether `manage.py` exists before assuming.

## Agent Behavior

Before implementing large features:

1. Inspect the existing project structure.
2. Identify current framework and package manager.
3. Propose a small implementation plan.
4. Modify only relevant files.
5. Add or update tests where practical.
6. Avoid introducing paid services unless requested.
7. Do not remove legal or moderation safeguards for convenience.

When uncertain, choose the safer product design.

## Development Style: Business Logic Planning Comments

This project uses a human-in-the-loop development style.

Codex should help plan business logic inside the source files with clear comments, but it should not silently implement all business-sensitive logic as a black box.

The goal is to let human developers understand what each model, field, function, service, form, and view is supposed to do before the implementation becomes complex.

## Skeleton-First Development

For complex or business-sensitive features, Codex should prefer this order:

1. Create the file/module structure.
2. Add module-level documentation.
3. Add class and function skeletons.
4. Add Traditional Chinese planning comments explaining the business intent.
5. Add minimal safe implementation only when the rule is obvious.
6. Leave explicit TODO comments where a human business decision is required.

Do not jump directly into full implementation for moderation, review visibility, company dispute handling, salary aggregation, anonymity, or employer permissions.

## File Header Style

Important domain files should start with a module-level docstring:

```python
"""
Created: YYYY-MM-DD
Author: Johnny Liu
Description: Short description of this file.

Development Notes:
- Explain the business role of this file.
- Explain important constraints.
- Explain future implementation decisions.
"""
```

Use the real creation date when creating a new file. If editing an existing file without a header, add one only if the file is an important domain file.

## Comment Language

Use Traditional Chinese for business logic comments.

Use English for framework names, library names, model names, field names, and technical identifiers.

Good:

```python
# 評論預設不得直接公開，必須先進入 pending_review。
status = models.CharField(...)
```

Bad:

```python
# set status
status = models.CharField(...)
```

## Comment Quality Rules

Comments should explain business intent, not repeat syntax.

Bad:

```python
# 公司名稱
display_name = models.CharField(max_length=255)
```

Better:

```python
# 前台顯示名稱：保留公司正式或使用者可理解的名稱，不應混入搜尋正規化邏輯。
display_name = models.CharField(max_length=255)
```

Bad:

```python
# TODO: implement
```

Better:

```python
# TODO: 決定公司統一編號是否在公司認領流程中必填。
# 這會影響公司去重、驗證強度與求職者投稿阻力。
```

## Business-Sensitive Areas

Codex must use skeleton-first planning comments for these areas unless explicitly told to fully implement them:

- Review publication rules
- Moderation status transitions
- Company report handling
- Company response permissions
- Salary range aggregation and visibility
- Anonymous reviewer protection
- Personally identifiable information detection
- Defamation-risk keyword handling
- Audit trail design
- Employer claim and verification flow
- Payment or premium access logic

## Human-Controlled Business Logic

Codex may create safe default implementations, but business decisions must remain visible.

When a business rule is uncertain, Codex should:

1. Add a clear planning comment.
2. Add a specific TODO explaining the unresolved decision.
3. Avoid hiding the decision inside clever code.
4. Summarize the decision point after editing.

## Django Model Comment Style

Django models should include comments that explain why each field exists.

Example:

```python
"""
Created: 2026-05-17
Author: Johnny Liu
Description: 公司資料模型。

Development Notes:
- Company 是平台的核心錨點，評論、薪資、工時與面試經驗都會掛在 Company 底下。
- 公司資料是求職決策資料，不是黑名單項目。
- display_name 負責前台顯示，normalized_name 負責搜尋與去重，兩者不要混用。
- 統一編號可作為未來公司驗證與公司認領流程的依據，但 MVP 階段不一定強制。
"""

from django.db import models


class Company(models.Model):
    """
    公司主資料。

    Business Rules:
    - 一間公司可以有多筆評論、薪資資料、面試經驗與公司回應。
    - 公司頁面應呈現結構化資訊，不應鼓勵使用者把公司當成黑名單項目。
    - 公司名稱搜尋與前台顯示要分離，避免為了搜尋方便破壞 UI 顯示。
    """

    # 前台顯示名稱：保留公司正式或使用者可理解的名稱。
    display_name = models.CharField(max_length=255)

    # 搜尋與去重用名稱：可用於移除空白、大小寫、全半形差異等正規化流程。
    normalized_name = models.CharField(max_length=255, db_index=True)

    # 統一編號：未來可用於公司驗證、公司認領與降低重複公司資料。
    # MVP 階段允許空值，避免投稿流程被公司資料完整性卡住。
    tax_id = models.CharField(max_length=20, blank=True)
```

## Re-Review Behavior

When asked to re-review the repository after AGENTS.md changes, Codex should:

1. Re-read AGENTS.md first.
2. Inspect the current project structure.
3. Identify files that violate the current development style.
4. Report issues before editing.
5. Prefer minimal edits.
6. Add planning comments only to important domain files.
7. Avoid comment noise in trivial utility files.
8. Run available checks after changes.

The review should focus on whether the current codebase matches:

- Python + uv workflow
- Django MVP architecture
- Human-readable business logic comments
- Moderation-first review design
- Structured workplace transparency product scope
- No blacklist, gossip board, or defamation-oriented feature design
