---
name: python-code-review
description: Review Python and Django code quality for this Taiwan workplace transparency platform.
---

# Python Code Review

## Name

python-code-review

## Description

Review Python, Django, HTMX, template, moderation, and test code for correctness, simplicity, safety, and maintainability.

## When to Use

Use this skill when reviewing:

- Django models, views, forms, templates, admin, or services
- moderation rule code
- tests using pytest or Django TestCase
- HTMX endpoints and partial templates
- Ruff-driven lint and formatting changes
- Python refactors

## Core Review Checklist

- Code uses Python 3.12+ idioms without clever abstraction.
- New application code has useful type hints.
- Business logic and moderation logic are not hidden inside templates or views.
- User input is validated at Django form, model, or service boundaries.
- Risk keywords and moderation rules are not hardcoded directly in views or templates.
- Database writes preserve original submitted content and sanitized public content separately.
- Public views never expose reviewer identity, private report data, or internal moderator notes.
- Querysets are explicit enough to avoid accidental data leaks.
- Tests cover moderation rules, privacy protections, and key model invariants.
- Ruff issues are fixed without unrelated churn.

## Required Output Format

```text
【Code Judgment】
🟢 Good Taste / 🟡 Mediocre / 🔴 Garbage

【Fatal Flaw】
[The worst correctness, security, privacy, or maintainability issue.]

【Required Changes】
- [Concrete code change]

【Tests Needed】
- [Focused pytest or Django TestCase coverage]

【Nice to Have】
- [Optional improvement, only if it pays for itself now]
```
