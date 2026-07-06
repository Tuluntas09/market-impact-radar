# Browser Smoke Tests

## Scope

v0.7B is a narrow QA pilot for critical local demo paths. It runs one Playwright Chromium project against a Vite development server at a mobile viewport. Run it from `frontend`:

```powershell
npm run test:browser
```

## Covered flow

- App header, Radar heading, and primary navigation render.
- A Radar asset tag opens Asset Detail and Back returns to Radar.
- Bitcoin tracking changes, persists after refresh, and can be removed.
- Impact Map opens Asset Detail and Back returns to Impact Map.
- A tracked asset enables Alert Preview; clearing rules produces zero candidates without breaking the interface.
- Provider Readiness shows Fixture provider as executable.
- KAP, Alpha Vantage, and Finnhub adapter stubs remain visibly disabled.
- Keyboard Tab reaches a visible interactive element.
- Unhandled page errors fail the test.

## Deterministic provider metadata

The test runs product data through the existing offline fixture path. Provider Readiness has no production offline fallback, so the smoke spec intercepts only the local `/providers` and `/providers/readiness` requests. These deterministic route mocks mirror the backend registry: fixture is the sole executable provider and all three external stubs are disabled. They contain no provider endpoints, credentials, or external network behavior.

## Boundaries

The suite does not exercise external providers, send notifications, or replace pytest and standalone API smoke. It intentionally avoids traces, videos, screenshots, a multi-browser matrix, and a large end-to-end suite. It also does not replace manual accessibility, screen-reader, visual, or exploratory testing.

Generated `playwright-report`, `test-results`, and local Playwright artifacts are ignored by the repository.