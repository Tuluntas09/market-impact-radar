# Portfolio Release Checklist

## Validation

- [x] Backend dependencies install in a fresh virtual environment.
- [x] Backend tests pass: 64 tests.
- [x] Backend application modules compile.
- [x] Frontend dependencies install with `npm ci`.
- [x] Detail, parity, compliance, accessibility, and documentation checks pass.
- [x] Chromium browser smoke passes.
- [x] Production frontend build passes.
- [x] Dependency audit reports zero vulnerabilities.
- [x] Standalone API smoke passes from an isolated database.
- [x] Markdown prohibited-language scan returns no matches.

## Packaging and hygiene

- [x] Seven intentional documentation screenshots exist and resolve from README/docs.
- [x] No SQLite database is required or included in the clean source copy.
- [x] No `.env` file, API key, credential, or secret is required.
- [x] `node_modules`, virtual environments, build output, caches, logs, and browser artifacts are excluded.
- [x] Playwright reports, traces, videos, and test results are ignored.
- [x] Disabled provider stubs remain visibly disabled and return HTTP 403 when execution is attempted.
- [x] Fixture remains the sole executable provider.

## Product boundary

- [x] User-facing copy remains descriptive and non-advisory.
- [x] Alert Preview remains preview only and sends no notifications.
- [x] No external API, scraping path, scheduler, authentication, or server-side watchlist is introduced.
- [x] Known limitations and provider authorization gates are reviewed.

## Release handoff

- [x] README setup and validation commands match the clean-copy verification.
- [x] Demo script, browser checklist, screenshot guide, and release notes are present.
- [ ] Create and push the release tag only after repository-owner review.
- [ ] Publish the release notes only after repository-owner approval.