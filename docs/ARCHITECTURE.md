# Architecture

## System overview

React/Vite provides the mobile Radar, browser-local watchlist, Impact Map, Settings, and offline fixture fallback. FastAPI exposes read, analytics, provider-readiness, ingestion, and alert-preview endpoints. SQLite stores canonical news, assets, mappings, and ingestion audits.

## Data and provider boundaries

Providers return raw items through a small protocol. Normalization owns canonical text, hashes, and provenance; deduplication checks URL, source/external ID, then content hash. The registry permits only the deterministic fixture provider. Disabled stubs have no network implementation and fail closed. No external API calls or scraping are present.

## Alert preview path

A pure service joins existing news and impact objects against request-supplied tracked symbols. `GET /alerts/rules` exposes backend rule metadata; `POST /alerts/preview` evaluates candidates without writing them to SQLite. Unknown rule IDs return HTTP 422, and an empty `enabled_rules` list returns zero candidates.

Settings sends the localStorage watchlist and uses backend rule metadata when available. When the backend is unavailable, it uses equivalent local metadata and evaluates deterministic fixtures in the browser. The parity script checks the shared contract and fixture results.

This path is preview only and descriptive. No notifications are sent. There are no notification permissions, service-worker notification code, delivery components, schedulers, external API calls, scraping implementations, secrets, or credentials.
## Asset Detail path

`GET /assets/{asset_symbol}/detail` composes the existing asset catalog, current news source, impact mappings, analytics metadata, and alert-preview service. It does not create another persistence model. The React view requests filtered detail through the API client and falls back to a pure local builder over bundled fixtures. In-app selected-asset state provides navigation without another routing dependency.
## Presentation layer boundary

The v0.7A demo helper is static interface content and documentation; it introduces no orchestration service or hidden state. Screenshots are captured from the same local deterministic application. Presentation copy does not alter provider execution, persistence, alert evaluation, or offline fallback behavior.