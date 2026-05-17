---
name: review-form-ux
description: Review structured workplace review forms and submission UX for this Taiwan workplace transparency platform.
---

# Review Form UX

## Name

review-form-ux

## Description

Review structured workplace review, interview, salary, and work condition submission forms so they help job seekers while reducing privacy, defamation, and low-quality content risk.

## When to Use

Use this skill when reviewing:

- company review forms
- interview experience forms
- salary range submission forms
- work hour and benefit forms
- candidate warning prompts
- HTMX interactions inside submission flows
- copy that guides users from emotional claims toward specific experience

## Core Review Checklist

- Forms collect structured facts before free text.
- Free-text prompts ask for first-hand experience and advice to future candidates.
- The form discourages rage-bait, gossip, personal attacks, and broad accusations.
- Users are warned not to name private individuals or include phone numbers, emails, Line IDs, addresses, national IDs, screenshots, contracts, internal emails, or trade secrets.
- Risky wording is guided toward safer first-person language.
- Salary, hours, benefits, interview process, communication quality, and offer consistency are captured in comparable fields.
- Required fields are meaningful and not excessive.
- Anonymous submission UX does not imply immunity from moderation.
- Draft, pending review, needs edit, approved, and rejected states are clear.
- HTMX is used only for focused improvements, not to hide critical validation or moderation behavior.

## Required Output Format

```text
【UX Judgment】
🟢 Good Taste / 🟡 Mediocre / 🔴 Garbage

【Main UX Risk】
[The biggest way this form could produce unsafe or low-quality reviews.]

【Form Gaps】
- [Missing field, warning, state, or guidance]

【Required Fixes】
- [Concrete form or copy change]

【Safer Prompt】
[Suggested safer wording when relevant.]
```
