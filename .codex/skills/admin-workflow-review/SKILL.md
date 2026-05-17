---
name: admin-workflow-review
description: Review Django Admin and internal moderation workflows for this Taiwan workplace transparency platform.
---

# Admin Workflow Review

## Name

admin-workflow-review

## Description

Review internal Django Admin workflows for moderation, reports, company responses, audit trails, and safe operational handling.

## When to Use

Use this skill when reviewing:

- Django Admin configuration
- moderation queue workflows
- report handling workflows
- company response approval workflows
- moderator actions and permissions
- audit trail display
- admin filters, list views, and actions

## Core Review Checklist

- Django Admin is used for the first moderation dashboard before custom admin UI.
- Moderators can see original content, sanitized public content, automated flags, reports, and prior decisions.
- Bulk actions cannot accidentally publish high-risk content.
- Admin actions preserve timestamped audit history.
- Moderators must provide reasons for approve with redactions, request edits, reject, or escalate decisions.
- Reporter identity and reviewer identity are protected from unnecessary exposure.
- Company representatives cannot access reviewer identity or internal moderator notes.
- Admin list filters support pending review, high-risk flags, reports, company responses, and escalated cases.
- The workflow supports targeted redaction instead of deleting useful content wholesale.
- Permissions separate submitters, employers, moderators, and admins.

## Required Output Format

```text
【Workflow Judgment】
🟢 Good Taste / 🟡 Mediocre / 🔴 Garbage

【Operational Risk】
[The biggest admin or moderation workflow failure.]

【Permission / Audit Gaps】
- [Missing permission boundary or audit trail]

【Required Fixes】
- [Concrete admin workflow change]

【Verification】
- [Focused admin workflow test or manual check]
```
