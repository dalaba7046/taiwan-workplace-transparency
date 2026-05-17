---
name: django-model-review
description: Review Django models, migrations, and data invariants for this Taiwan workplace transparency platform.
---

# Django Model Review

## Name

django-model-review

## Description

Review Django models, migrations, and data invariants for this Taiwan workplace transparency platform.

## When to Use

Use this skill when reviewing:

- Django model changes
- Django migrations
- moderation case data structures
- review, interview, salary, work condition, report, company response, or user account models
- admin-facing data changes
- database constraints and query ownership

## Core Review Checklist

- PostgreSQL and Django ORM are the baseline data layer.
- The schema supports Company, Review, Interview Experience, Salary Entry, Work Condition Entry, Company Response, Report / Moderation Case, and User Account.
- Original submitted content is never overwritten by sanitized public content.
- Public content is gated by moderation status.
- Public review data cannot expose submitter identity.
- Company responses use the same moderation pipeline as user reviews.
- Moderation cases preserve automated flags, decision reason, moderator identity, timestamps, and audit history.
- Reports target specific content or fields instead of deleting company pages by default.
- The model avoids generic public comment threads that would turn the product into a forum.
- The model avoids employer-controlled deletion of lawful negative reviews.
- Indexes and constraints support company search, moderation queues, and duplicate/spam review without speculative complexity.

## Required Output Format

```text
【Schema Judgment】
🟢 Good Taste / 🟡 Mediocre / 🔴 Garbage

【Data Model Issues】
- [Problem in model shape, ownership, relation, or constraint]

【Safety Invariants】
- [Invariant that must hold or is currently violated]

【Required Changes】
- [Concrete Django model, migration, or constraint change]

【Test / Constraint Suggestions】
- [Focused test or database constraint worth adding]
```
