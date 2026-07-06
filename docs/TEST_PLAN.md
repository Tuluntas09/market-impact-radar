# Test Plan

## Backend

From `backend`, run `python -m pytest -p no:cacheprovider` and `python -m compileall app`. Coverage includes deterministic mappings, filters, database isolation, ingestion and deduplication, provenance, analytics, provider readiness, endpoint compatibility, and alert-preview behavior.

Alert coverage verifies fixture and persisted states, tracked-asset cases, all six rule definitions, confidence and rule filters, limits, deterministic ordering, metadata, unknown rule IDs returning HTTP 422, and empty `enabled_rules` returning zero candidates.

## Frontend

From `frontend`, run:

```powershell
npm run test:parity
npm run test:compliance
npm run build
npm audit --audit-level=moderate
```

The parity script checks IDs, defaults, preview-only flags, evaluator coverage, ordered fixture candidates, matched rules, and duplicate prevention. The compliance scan checks user-facing source, and the production build verifies compilation.

## Standalone smoke check

Start the API with an isolated SQLite path. Verify core read endpoints, Impact Map analytics, provider metadata and readiness, rule metadata, alert preview with empty and populated tracked assets, alert preview with empty enabled rules, fixture ingestion, and fail-closed behavior for `kap_stub`.

These checks validate a descriptive preview only. No notifications are sent. The implementation has no notification permissions, service-worker notification code, scheduler, external API calls, scraping, secrets, or credentials.
## Asset Detail tests

Backend tests cover fixture and persisted states, HTTP 404 for unknown assets, minimum-confidence and relation filters, limits, breakdowns, deterministic ordering, optional alert preview, and existing endpoint compatibility. `npm run test:asset-detail` checks the offline fixture contract, filters, preview behavior, and unknown-asset handling. Parity, compliance, production build, and standalone endpoint smoke checks remain required.
## v0.6B interaction and accessibility checks

Run `npm run test:accessibility` with the existing detail, parity, compliance, build, and audit commands. The check verifies native Asset Detail entry buttons, current-page navigation semantics, pressed filter state, labeled selectors, absence of clickable div patterns, visible-focus CSS, and narrow-screen overflow safeguards. Complete [QA Browser Checklist](QA_BROWSER_CHECKLIST.md) manually for keyboard, mobile, persistence, offline, ingestion, and disabled-provider behavior.
## v0.7A documentation and presentation checks

Run `npm run test:docs` to verify README feature coverage, required demo documents, screenshot naming, and safe local-only framing. Existing detail, parity, compliance, accessibility, build, audit, backend, Markdown, and standalone smoke checks remain required. Follow the screenshot guide when presentation copy or layouts change materially.
## v0.7B automated browser smoke

Run `npm run test:browser` from `frontend`. A single Chromium project starts Vite and exercises the critical demo path at a mobile viewport: Radar load, Radar and Impact Map entry into Asset Detail, Back navigation, watchlist persistence after refresh, Alert Preview rule clearing, Provider Readiness blocked states, and initial keyboard focus. Deterministic local route mocks cover only `/providers` and `/providers/readiness`; their metadata mirrors the registry and keeps fixture as the sole executable provider. Backend behavior remains covered by pytest and standalone API smoke.
## v0.8A clean-copy release verification

Create a generated-file-free copy outside the active tree, install backend requirements into a fresh virtual environment, and install frontend dependencies with `npm ci`. Run backend tests/compileall, all frontend static checks, Chromium smoke, build, audit, documentation scan, and standalone API smoke against an isolated SQLite path. Record the environment, commands, results, warnings, and README deviations in `CLEAN_CLONE_VERIFICATION.md`; complete `RELEASE_CHECKLIST.md` before proposing a tag.