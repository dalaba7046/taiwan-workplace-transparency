# Development Roadmap

This roadmap is the working checklist for the Django MVP.

Before each commit, compare the staged changes against this list and summarize:

- Which roadmap item the commit advances.
- Whether the commit changes business-sensitive behavior.
- Whether any TODO decision was intentionally left unresolved.
- Which checks were run.

## Development Checklist

1. [x] Company model foundation
   - [x] Add clear business-intent comments for `Company`.
   - [x] Confirm fields: `name`, `normalized_name`, `industry`, `location`, `website`.
   - [x] Create migration.
   - [x] Register the model in Django Admin.
   - [x] Add Company model tests.

2. [x] Company Admin usability
   - [x] Show company name, industry, location, and website in the admin list.
   - [x] Support searching by company name and normalized name.
   - [x] Support filtering by industry and location.
   - [x] Keep `created_at` and `updated_at` read-only.
   - [x] Add a basic admin configuration test.

3. [x] Local database initialization
   - [x] Use SQLite for local learning and early MVP development.
   - [x] Run migrations.
   - [x] Create a superuser.
   - [x] Add the first company manually through `/admin/`.

4. [ ] Review model skeleton
   - Add a safe skeleton before implementing full review behavior.
   - Include the core concepts: `company`, `original_content`, `public_content`, `moderation_status`, `moderation_reason`, `quality_score`, `created_at`, `updated_at`.
   - Default new reviews to `pending_review`.

5. [ ] Moderation status enum
   - Add explicit status choices:
     - `pending_review`
     - `needs_user_edit`
     - `approved`
     - `approved_with_redactions`
     - `rejected`
     - `escalated`
   - Do not implement complex transition logic yet.
   - Use model choices to constrain valid status values.

6. [ ] Review Admin moderation dashboard
   - Use Django Admin as the first moderation dashboard.
   - Filter by `moderation_status`.
   - Search by company, role title, and content.
   - Protect `original_content` from accidental overwrite.
   - Let moderators maintain `public_content`.
   - Keep `created_at` and `updated_at` read-only.

7. [ ] Publication safety tests
   - Test that a new review defaults to `pending_review`.
   - Test that only `approved` and `approved_with_redactions` reviews are public.
   - Prefer queryset/helper tests before building public pages.

8. [ ] Moderation rule module skeleton
   - Add `app/moderation/rules.py`.
   - Add skeleton functions:
     - `detect_personal_identifiers`
     - `detect_defamation_risk`
     - `detect_confidential_material`
     - `score_review_quality`
   - Use TODO comments for unresolved business decisions.

9. [ ] First simple moderation rule
   - Implement email and phone detection only.
   - Add tests.
   - Return flags only; do not auto-reject or auto-publish content.

10. [ ] Review submission form
    - Add a Django Form.
    - Do not use HTMX yet.
    - Submitted reviews must be created as `pending_review`.
    - Form copy must warn users not to include personal data, natural person names, confidential documents, or unverified accusations.

## Current Recommendation

Start with items 1, 2, and 3:

Company model -> migration -> Admin -> local SQLite migrate -> superuser -> manually add the first company.
