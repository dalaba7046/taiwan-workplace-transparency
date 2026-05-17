# MODERATION_POLICY.md

## Purpose

This document defines the moderation pipeline for user-generated workplace content.

Every public review, interview experience, salary note, work condition entry, company response, and abuse report should be evaluated for safety, privacy, and usefulness.

## Moderation Goals

- Protect job seekers from misleading or abusive content.
- Protect submitters from identity exposure.
- Reduce defamation, harassment, trade secret, and privacy risks.
- Preserve useful factual workplace information.
- Keep moderation decisions auditable.

## Content States

- `draft`: user is still editing.
- `pending_review`: submitted and hidden from public view.
- `needs_user_edit`: blocked until the submitter rewrites risky or low-quality content.
- `approved`: safe for public display.
- `approved_with_redactions`: public after removing risky segments.
- `rejected`: not publishable.
- `escalated`: requires senior moderation or legal review.

## Required Automated Checks

The first moderation layer should flag:

1. Personally identifiable information.
2. Direct naming of natural persons.
3. Phone numbers, emails, addresses, national IDs, Line IDs, and private social accounts.
4. Defamation-risk keywords written as conclusions.
5. Criminal or legal accusation keywords.
6. Hate speech, threats, harassment, or brigading language.
7. Confidential documents, screenshots, contracts, internal emails, source code, customer lists, or trade secrets.
8. Empty, vague, or low-quality submissions.
9. Duplicate or spam submissions.

Automated checks should not publish or permanently reject content by themselves. They should produce flags and suggested actions for human review.

## Human Review Rules

Moderators should prefer structured, specific, first-hand experience over emotional conclusions.

Approve content when it:

- Describes the submitter's own experience.
- Avoids naming private individuals.
- Avoids private identifiers and confidential materials.
- Uses specific workplace facts instead of broad accusations.
- Gives future candidates useful context.

Request edits when the useful core is salvageable but wording is risky.

Reject content when it is mainly harassment, private data exposure, confidential leakage, spam, fabricated content, or unverifiable accusation.

Escalate content when it includes legal threats, serious criminal allegations, public-interest claims involving named public representatives, or complex company disputes.

## Redaction Rules

Redactions should be targeted. Remove the risky segment, not the entire review, when the remaining content is useful and safe.

Examples:

- Replace a named private person with a role description.
- Remove phone numbers, emails, addresses, IDs, and private account handles.
- Remove screenshots or document excerpts while preserving a structured description of the experience.
- Convert conclusory accusations into neutral first-person wording only when the submitter confirms the rewrite.

## Audit Trail

The system should store:

- Original submitted content.
- Sanitized public content.
- Automated flags.
- Moderation decision.
- Moderation reason.
- Moderator identity.
- Reporter identity when applicable.
- Company response when applicable.
- Timestamped decision history.

## Public Transparency

Public pages may show limited moderation context, such as:

- whether a review was edited for privacy
- whether a company has responded
- whether a disputed segment is under review

Do not expose reviewer identity, moderator private notes, or internal risk scoring details.
