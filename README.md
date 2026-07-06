# Market Impact Radar

Market Impact Radar is a mobile-first portfolio prototype that maps development news to affected assets with transparent, non-advisory explanations. It emphasizes provenance, deterministic rules, offline resilience, and clear boundaries around data-provider authorization.

> Descriptive development context only. Not investment advice.

## What the app does

- **Radar:** presents fixture news with affected assets, relation types, confidence, provenance, and watchlist matches.
- **Watchlist:** stores tracked assets in browser localStorage.
- **Impact Map:** summarizes dataset coverage by asset, relation type, confidence, and sector.
- **Asset Detail:** explains one asset's related mappings, news, provenance, and optional alert-candidate preview.
- **Alert Preview:** evaluates deterministic local rules for tracked assets. Preview only; no notifications are sent.
- **Provider Readiness:** exposes fixture-only execution and fail-closed external adapter stubs.
- **Fixture ingestion:** normalizes, deduplicates, and persists deterministic local news in SQLite.
- **Offline fixture fallback:** keeps the core interface usable when the backend is unavailable.

## What the app does not do

The project does not use external APIs, scraping, provider credentials, authentication, server-side watchlists, notification delivery, background scheduling, portfolio state, or AI classification. Disabled provider stubs contain no network implementation.

## Architecture

- React and Vite provide the mobile-first interface and deterministic offline builders.
- FastAPI exposes read, analytics, provider-readiness, ingestion, alert-preview, and asset-detail endpoints.
- SQLite stores canonical ingested news, mappings, assets, and ingestion audits.
- Browser localStorage stores only the local watchlist.
- A deterministic impact engine creates explainable news-to-asset mappings.

See [Architecture](docs/ARCHITECTURE.md), [MVP Scope](docs/MVP_SCOPE.md), and [Data Sources Policy](docs/DATA_SOURCES_POLICY.md).

## Local setup

Backend (Python 3.11+):

```powershell
cd backend
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

Frontend:

```powershell
cd frontend
npm install
npm run dev
```

The backend database defaults to `backend/data/market_impact_radar.db`. Set `MARKET_IMPACT_DB_PATH` to use another local path. Empty storage uses deterministic in-memory fixtures.

## Validation

Backend:

```powershell
cd backend
python -m pytest -p no:cacheprovider
python -m compileall app
```

Frontend:

```powershell
cd frontend
npm run test:detail
npm run test:parity
npm run test:compliance
npm run test:accessibility
npm run test:docs
npm run test:browser
npm run build
npm audit --audit-level=moderate
```

The browser smoke uses the locally installed Chromium-based Microsoft Edge channel configured in Playwright; it does not require a separate browser download.

## Demo flow

1. Open Radar and explain the fixture-backed source indicator.
2. In Settings, run fixture ingestion.
3. Track USDTRY, GARAN, and BTC in Watchlist.
4. Show watchlist matches in Radar and open Asset Detail.
5. Use Impact Map to explain aggregate mapping coverage.
6. Show preview-only candidates in Alert Preview.
7. Show fixture-only execution and disabled adapters in Provider Readiness.
8. Stop the backend and demonstrate offline fallback.

See the complete [Demo Script](docs/DEMO_SCRIPT.md) and [Presentation Notes](docs/PRESENTATION_NOTES.md).

## Screenshots

| Radar | Impact Map | Asset Detail |
| --- | --- | --- |
| ![Radar mobile](docs/assets/radar-mobile.png) | ![Impact Map mobile](docs/assets/impact-map-mobile.png) | ![Asset Detail mobile](docs/assets/asset-detail-mobile.png) |

Additional captures and preparation steps are listed in the [Screenshot Guide](docs/SCREENSHOT_GUIDE.md).

## Current limitations

- Development fixtures are the only executable source.
- User preferences are browser-local.
- Alert candidates are ephemeral and do not trigger delivery.
- Analytics describe the available dataset and do not forecast outcomes.
- SQLite and the local API are intended for demonstration and local development.

## Roadmap

Completed phases cover the skeleton, watchlist, ingestion foundation, analytics, provider governance, alert preview, Asset Detail, accessibility QA, and presentation polish. A future authorized-provider pilot requires legal and terms review before any network adapter is implemented. See [Roadmap](docs/ROADMAP.md).
## Automated browser smoke

v0.7B adds a narrow Playwright pilot for the critical local demo flow. From `frontend`, run `npm run test:browser`. One Chromium project verifies Radar, Asset Detail and Back, watchlist persistence, Impact Map, Alert Preview controls, Provider Readiness, and basic keyboard focus. Provider metadata is supplied through deterministic local route mocks matching the backend registry; product data remains on the offline fixture path. The pilot does not replace manual accessibility or screen-reader testing and sends no notifications.
## Release readiness

v0.8A verifies the packaged project from a generated-file-free copy under `C:\tmp`. Fresh Python and Node dependency installs, backend tests, frontend checks, Chromium browser smoke, production build, API smoke, and local startup are validated without a committed database, `.env` file, secret, or generated build output. See [Clean-Clone Verification](docs/CLEAN_CLONE_VERIFICATION.md), [Release Checklist](docs/RELEASE_CHECKLIST.md), and [Portfolio Release Notes](docs/PORTFOLIO_RELEASE_NOTES.md).