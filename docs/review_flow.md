# Review Flow

## Principle

The review flow should guide users toward specific workplace experiences, not emotional conclusions.

Structured fields should carry most of the product value. Free-form text should be limited, guided, and moderated.

## User Submission Flow

1. User selects or creates a company.
2. User chooses submission type: company review, interview experience, salary entry, or work condition entry.
3. Form collects structured fields first.
4. Free-text prompts ask for specific experience and advice to future candidates.
5. Client and server validation check required fields and basic format.
6. Automated moderation checks create flags.
7. Submission is stored as `pending_review`.
8. A moderation case is created.
9. User sees that the content is awaiting review.

## Moderation Flow

1. Moderator opens the pending moderation case.
2. Moderator reviews structured fields, original content, automated flags, and duplicate signals.
3. Moderator chooses one decision:
   - approve
   - approve with redactions
   - request user edits
   - reject
   - escalate
4. System stores the decision, reason, moderator identity, and timestamp.
5. Approved content creates or updates the sanitized public version.
6. Rejected or escalated content remains hidden from public view.

## Report Flow

1. User or company reports specific content.
2. Reporter identifies the exact sentence or field being challenged.
3. Reporter selects a reason: privacy, false information, confidential information, personal attack, spam, or other.
4. System creates a moderation case tied to the target content.
5. High-risk reported segments may be temporarily hidden while reviewed.
6. Moderator decides whether to keep, redact, request edits, reject, or escalate.

## Company Response Flow

1. Verified company representative submits a response to a specific review.
2. Response enters the same moderation pipeline.
3. Response must address the content without threatening, doxxing, or attacking the reviewer.
4. Approved response appears near the review.
5. Company cannot remove the original review through payment or normal response tools.

## Quality Score Inputs

The review quality score should reward:

- structured fields completed
- role and time period clarity
- specific first-hand experience
- actionable advice for candidates
- neutral wording

The score should penalize:

- vague claims
- emotional insults
- unsupported accusations
- private identifiers
- duplicated content
- confidential material

Quality score should help moderation and sorting, but it should not replace human review.

## Public Display Rules

- Show company summaries from aggregated approved data.
- Show salary, work hour, benefit, and interview summaries when enough approved entries exist.
- Avoid "worst company" rankings.
- Avoid blacklists.
- Avoid exposing private reviewer identity.
- Show when a company has responded.
- Show limited moderation context when useful for trust.
