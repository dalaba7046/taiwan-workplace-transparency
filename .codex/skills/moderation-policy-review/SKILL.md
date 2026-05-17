---
name: moderation-policy-review
description: Review moderation policies, user-generated workplace content flows, and safety rules for this Taiwan workplace transparency platform.
---

# Moderation Policy Review

## Name

moderation-policy-review

## Description

Review moderation policies, user-generated workplace content flows, and safety rules for this Taiwan workplace transparency platform.

## When to Use

Use this skill when reviewing:

- moderation policy changes
- review submission flows
- abuse report flows
- company response behavior
- automated moderation checks
- public display rules for user-generated workplace content

## Core Review Checklist

- Job seekers remain the primary beneficiary.
- Every public user-generated review passes through moderation.
- Original submitted content is preserved separately from sanitized public content.
- High-risk content is hidden until reviewed.
- The system checks for personal identifiers, natural person names, phone numbers, emails, addresses, national IDs, Line IDs, and private social accounts.
- The system flags defamation-risk conclusions, criminal accusations, hate speech, harassment, brigading, trade secrets, confidential documents, low-quality submissions, duplicates, and spam.
- Company reports challenge specific content, not entire company pages by default.
- Company responses cannot threaten reviewers, demand identity disclosure, doxx users, or suppress lawful criticism.
- The product does not become a blacklist, anonymous gossip board, or defamation platform.
- Moderation decisions are timestamped and auditable.

## Required Output Format

```text
【Taste Rating】
🟢 Good Taste / 🟡 Mediocre / 🔴 Garbage

【Fatal Risk】
[The highest-risk moderation or safety issue, if any.]

【Policy Gaps】
- [Specific missing rule or unsafe behavior]

【Required Fixes】
- [Concrete fix required before implementation or merge]

【Safer Alternative】
[A safer wording, flow, or product design when relevant.]
```
