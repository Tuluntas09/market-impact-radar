# Portfolio Release Notes Draft

## Suggested release

- **Tag:** `v0.8.0`
- **Title:** `Market Impact Radar v0.8.0 — Portfolio Release Candidate`

## Product summary

Market Impact Radar is a mobile-first local prototype that maps development news to affected assets with transparent relation types, confidence, explanations, and provenance. It combines deterministic ingestion, browser-local tracking, descriptive analytics, asset detail, preview-only alert rules, provider governance, and offline fixture fallback.

## Key features

- Radar with explainable news-to-asset mappings.
- Browser-local Watchlist and relevant-news filtering.
- Impact Map dataset-coverage summaries.
- Asset Detail with filters, breakdowns, provenance, and related news.
- Alert Preview with six deterministic rules and no delivery.
- Fixture ingestion, normalization, provenance, deduplication, and SQLite storage.
- Provider Readiness with fixture-only execution and three fail-closed stubs.
- API-first frontend behavior with deterministic offline fallback.
- Accessible mobile navigation and automated Chromium smoke coverage.

## Technical architecture

React/Vite provides the frontend, localStorage preferences, API client, and offline builders. FastAPI exposes read, analytics, ingestion, provider-readiness, alert-preview, and asset-detail endpoints. SQLite stores canonical local ingestion records and audits. Shared deterministic metadata and parity checks align browser and backend behavior.

## Verification summary

- Fresh Python and Node installations succeeded from declared manifests.
- Backend: 64 tests passed; compileall passed.
- Frontend: detail, parity, compliance, accessibility, and documentation checks passed.
- Browser: one Chromium smoke passed across critical demo paths.
- Build: 29 modules transformed successfully.
- Audit: zero vulnerabilities.
- API smoke: all expected read endpoints returned 200; unknown asset returned 404; disabled KAP stub returned 403.

## Compliance boundary

The release is descriptive and non-advisory. It uses no external provider calls, scraping, secrets, authentication, scheduler, or notification delivery. Alert candidates are ephemeral. Disabled adapters contain no external network implementation and remain blocked pending authorization and terms review.

## Screenshots

- Radar
- Watchlist
- Impact Map
- Asset Detail
- Alert Preview
- Provider Readiness
- Offline fallback

All seven images are intentionally tracked under `docs/assets` and referenced by the portfolio documentation.

## Known limitations

- Deterministic development fixtures are the only executable source.
- SQLite and the API are local-development infrastructure.
- Watchlist state remains browser-local.
- Browser smoke uses one installed Chromium-based Edge project.
- Automated checks do not replace screen-reader or complete manual accessibility testing.
- No production deployment or operational monitoring is included.

## Suggested next phases

1. Repository-owner review and tagged portfolio release.
2. Clean deployment documentation for a chosen hosting environment, without enabling external providers.
3. Legal and terms review for one official or licensed provider pilot before any network adapter work.