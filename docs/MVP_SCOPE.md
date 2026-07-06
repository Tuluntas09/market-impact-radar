# MVP Scope

## In scope

The completed prototype includes deterministic fixtures, read APIs, tracked-asset filters, browser-local watchlists, API-first frontend loading with offline fallback, fixture ingestion, provenance, deduplication, SQLite storage, descriptive Impact Map analytics, provider-readiness metadata, and Alert Preview.

## v0.5B preview scope

Deterministic alert-candidate evaluation, backend rule metadata, local controls, minimum-confidence filtering, API-first computation, offline fallback, and preview cards are in scope. The frontend uses `GET /alerts/rules` when available and local rules when offline. Unknown rule IDs return HTTP 422; an empty `enabled_rules` list returns zero candidates.

Alert Preview remains preview only and descriptive. Candidate counts are not rankings or investment advice. No notifications are sent.

## Out of scope

Notification permissions, service-worker notification code, delivery channels, schedulers, authentication, server-side user preferences, live providers, external API calls, scraping, secrets, credentials, and persistence beyond SQLite news data and browser localStorage are out of scope.
## v0.6 Asset Detail scope

Asset-specific summaries, mapping filters, confidence and relation breakdowns, related news, provenance, browser-local tracked state, and optional alert candidate preview are in scope. The backend uses persisted records when present and deterministic fixtures otherwise; the frontend has a matching offline fallback. The feature does not add data acquisition, user accounts, notification delivery, background processing, or portfolio state.
## v0.6B stabilization scope

Browser interaction verification, native-control semantics, visible focus, compact-screen layout safeguards, state preservation, lightweight static checking, and manual QA documentation are in scope. Product data behavior is unchanged. No provider connection, notification delivery, external API, scraping, credential, authentication, server-side watchlist, or scheduler is added. The app remains descriptive and non-advisory.
## v0.7A presentation scope

Professional product framing, clearer fixture and empty states, a static Settings demo checklist, portfolio documentation, and reproducible local screenshots are in scope. Data behavior and persistence boundaries are unchanged. No external provider, delivery channel, authentication, scheduler, scraping path, secret, or portfolio state is added.