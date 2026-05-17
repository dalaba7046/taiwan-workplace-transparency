# MVP Scope

## Goal

Build the smallest useful version of a structured workplace transparency product for Taiwan job seekers.

The MVP should answer three questions before a candidate applies or accepts an offer:

1. What is this company like to interview with?
2. What salary, hours, and benefits have people reported?
3. Are there moderated, specific warnings a candidate should consider?

## Core Entities

- Company
- Review
- Interview Experience
- Salary Entry
- Work Condition Entry
- Company Response
- Report / Moderation Case
- User Account

## In Scope

- Company search.
- Company profile page.
- Structured company review submission.
- Structured interview review submission.
- Salary range submission.
- Work hour and benefit indicators.
- Review quality score.
- Abuse report button.
- Basic moderation dashboard.
- Company response area.
- Public display of approved and sanitized content.

## Out of Scope

- Job board.
- Resume builder.
- Paid employer branding.
- Public anonymous forum.
- Worst company ranking.
- Blacklist feature.
- Public document leak hosting.
- Payment system.
- Advanced analytics.
- Employer tools beyond claim, response, and verified company facts.

## MVP Product Rules

- No public content appears before moderation.
- Review forms should prefer structured fields over open-ended text.
- Basic risk information should not be fully paywalled.
- Company responses are allowed, but companies cannot pay to delete negative lawful reviews.
- The UI should avoid rage-bait wording and ranking mechanics that encourage harassment.

## Recommended First Implementation Milestone

Implement the foundation before building the full UI:

1. Define Django models, migrations, forms, and moderation rule modules for company, review, interview, salary, work condition, report, and moderation case.
2. Implement moderation rule functions that produce flags without publishing or rejecting automatically.
3. Add pytest or Django TestCase coverage for privacy, defamation-risk, confidential-material, low-quality, and spam-like content checks.
4. Use Django Admin for the first moderation dashboard instead of building custom admin UI.
5. Build template-first submission and moderation views, using HTMX only where it removes full-page refresh friction.
6. Build a minimal internal flow: submit structured review -> create pending moderation case -> approve or request edits -> expose sanitized public version.

This milestone proves the core data and safety model before spending time on visual polish.
