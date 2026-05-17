# Data Model

## Design Principle

The data model should make the safe path the default path.

User submissions should be stored separately from public content so the platform can preserve auditability without exposing risky text.

## Proposed Entities

### Company

- id
- name
- normalizedName
- aliases
- industry
- location
- website
- claimedByUserId
- createdAt
- updatedAt

### User Account

- id
- role: `job_seeker`, `employer`, `moderator`, `admin`
- email
- displayName
- createdAt
- updatedAt

Public pages must not expose reviewer identity.

### Review

- id
- companyId
- submitterId
- employmentStatus
- roleTitle
- departmentLabel
- tenureRange
- rating
- structuredPros
- structuredCons
- adviceForCandidates
- jobDescriptionAccuracy
- managementStyleExperience
- originalContent
- publicContent
- qualityScore
- moderationStatus
- createdAt
- updatedAt

### Interview Experience

- id
- companyId
- submitterId
- roleTitle
- interviewStageCount
- interviewDifficulty
- communicationQuality
- processDescription
- offerOutcome
- originalContent
- publicContent
- qualityScore
- moderationStatus
- createdAt
- updatedAt

### Salary Entry

- id
- companyId
- submitterId
- roleTitle
- employmentType
- currency
- salaryMin
- salaryMax
- payPeriod
- bonusDescription
- year
- moderationStatus
- createdAt
- updatedAt

### Work Condition Entry

- id
- companyId
- submitterId
- roleTitle
- averageWeeklyHoursRange
- overtimeFrequency
- remoteWorkPolicy
- benefitTags
- leavePolicyExperience
- moderationStatus
- createdAt
- updatedAt

### Company Response

- id
- companyId
- reviewId
- responderUserId
- originalContent
- publicContent
- moderationStatus
- createdAt
- updatedAt

### Report / Moderation Case

- id
- targetType
- targetId
- reporterUserId
- reason
- challengedText
- status
- automatedFlags
- moderatorId
- decision
- decisionReason
- createdAt
- updatedAt

### Moderation Event

- id
- moderationCaseId
- actorUserId
- action
- note
- createdAt

## Core Relationships

- A company has many reviews, interview experiences, salary entries, work condition entries, company responses, and reports.
- A user may submit content, report content, respond as an employer, or moderate content depending on role.
- A moderation case belongs to one target item.
- A moderation case has many moderation events.

## Invariants

- Public content must not be visible until its moderation status is approved.
- Original submitted content must never be overwritten by sanitized public content.
- Public review data must not expose submitter identity.
- Company responses use the same moderation pipeline as user reviews.
- Reports challenge specific content instead of removing whole company pages by default.
- Moderation decisions must be timestamped and auditable.

## Notes for Future Schema Work

Prefer enums and structured fields over free-form strings where comparison matters:

- moderation status
- user role
- interview difficulty
- pay period
- overtime frequency
- report reason

Avoid building a generic comment table in the MVP. It invites forum behavior and makes moderation harder.
