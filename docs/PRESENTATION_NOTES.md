# Presentation Notes

## 30-second pitch

Market Impact Radar is a mobile-first prototype for tracing how development news maps to affected assets. Every mapping includes a relation type, confidence, explanation, and provenance. The project combines deterministic fixture ingestion, browser-local tracking, aggregate coverage views, asset detail, rule-based alert preview, and offline fallback while keeping external provider access disabled until authorization is complete.

## Two-minute narrative

Start with Radar to show the core unit: a news item, its source, affected assets, and transparent explanations. Track several fixture-supported assets and show how local preferences highlight relevant news. Open Asset Detail to move from a broad story into one asset's complete mapping context. Use Impact Map to summarize coverage across the dataset. In Settings, show ephemeral alert candidates and then Provider Readiness, where fixture-only execution and disabled adapters make the governance boundary visible. Finish by stopping the backend and demonstrating deterministic offline fallback.

## Technical architecture

React/Vite owns the mobile interface, localStorage watchlist, API client, and offline builders. FastAPI exposes deterministic read, analytics, ingestion, alert-preview, provider-readiness, and asset-detail endpoints. SQLite stores canonical local ingestion results and audit records. Shared metadata and parity checks keep backend and frontend rule behavior aligned.

## Why provider readiness is disabled by design

Provider adapters are governance boundaries, not placeholders for hidden network behavior. Each disabled stub fails closed and carries capability metadata for licensing, attribution, credential, and redistribution review. Only deterministic fixtures can execute.

## Why Alert Preview sends nothing

Alert Preview demonstrates rule evaluation without delivery risk or user-account complexity. Candidates are computed on request, never persisted, and never sent through browser, email, SMS, or push channels.

## Portfolio value

- Explainable deterministic domain logic rather than opaque classification.
- Clear data provenance and provider-governance boundaries.
- API-first behavior with resilient offline computation.
- Backend/frontend rule parity and compliance scanning.
- Mobile accessibility, responsive QA, and reproducible demo states.
- Focused documentation for architecture, testing, presentation, and policy.

## Known limitations

The project uses development fixtures, local SQLite, and browser-local preferences. It has no production deployment, external provider, user identity, notification delivery, or automated end-to-end browser suite.

## Suggested next phases

1. Add a narrowly scoped automated browser smoke harness if manual regression cost grows.
2. Complete legal and terms review for one official or licensed provider pilot.
3. Define retention, attribution, and operational monitoring before enabling any network adapter.