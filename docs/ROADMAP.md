# Roadmap

- **v0.1 — Skeleton (complete):** fixtures, deterministic mapping, read API, Radar, tests, and docs.
- **v0.2 — Local watchlist (complete):** tracked assets, filtering, API client, and offline fallback.
- **v0.3 / v0.3B — Ingestion foundation and hardening (complete):** provider abstraction, fixture normalization, provenance, deduplication, SQLite, audits, compatibility, and isolation.
- **v0.4A — Impact Map analytics (complete):** deterministic coverage summaries, filters, contributor news, tracked markers, and offline computation.
- **v0.4B — Authorized provider readiness (complete):** static registry, disabled stubs, capability metadata, governance UI, and terms checklist.
- **v0.5 — Alert Rules Preview (complete):** tracked-asset candidates, six deterministic rules, confidence controls, and offline evaluation.
- **v0.5B — Interaction hardening and rule parity (complete):** backend rule metadata, frontend metadata fallback, strict unknown-ID validation, empty-rule behavior, deterministic candidate parity, and expanded preview states.
- **Next phase — Authorized provider pilot:** legal and terms review, one licensed or official integration, controlled manual ingestion, and a source-specific retention policy.

Alert Preview remains preview only: no notifications are sent, and no notification permissions, service-worker notification code, or scheduler exists. Candidate counts are descriptive mappings, not rankings or investment advice. External API calls, scraping, secrets, and credentials remain absent.
- **v0.6 — Asset Detail View (complete):** asset-specific mapping summaries, filters, provenance, tracked state, optional alert preview, API-first loading, and deterministic offline fallback.
- **Next phase — Interaction verification and accessibility hardening:** focused browser checks for navigation, keyboard use, responsive layout, loading states, and offline transitions.
- **v0.6B — Browser interaction, accessibility, and responsive QA (complete):** keyboard semantics, visible focus, preserved Impact Map filters, compact-screen hardening, pragmatic static checks, and documented browser verification.
- **Next phase — Automated browser smoke pilot:** consider a narrowly scoped browser harness only if repeated manual QA becomes costly.
- **v0.7A — Presentation polish and demo documentation (complete):** clearer product framing, refined start states, Settings demo checklist, portfolio README, presentation script, and local screenshots.
- **Next phase — Automated browser smoke pilot:** preserve the documented demo path with a small, maintainable regression harness if needed.
- **v0.7B — Automated Browser Smoke Pilot (complete):** one Chromium project covering critical demo navigation, watchlist persistence, preview controls, provider blocked states, and basic focus.
- **Next phase — Release packaging and repository hygiene:** consolidate version notes, verify clean-clone setup, and define a tagged portfolio release checklist.
- **v0.8A — Clean-Clone Release Verification and Portfolio Packaging (complete):** clean-copy installation, full regression, release checklist, release-note draft, screenshot verification, and standalone startup/API evidence.
- **Next phase — Portfolio release review:** repository-owner review and optional `v0.8.0` tag. Any provider pilot remains gated by legal, licensing, attribution, and retention review.