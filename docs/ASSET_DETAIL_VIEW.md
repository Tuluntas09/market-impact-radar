# Asset Detail View

## Purpose

Asset Detail is a descriptive view over existing news-to-asset impact mappings. It helps users inspect which news items map to one asset, why each relation exists, how mapping confidence is distributed, which provenance applies, and whether the asset is tracked in browser-local storage.

It does not rank investment attractiveness or provide market-direction prompts. Confidence describes the strength of the deterministic mapping, not expected price movement. Relation types explain the rule-based reason that an asset is associated with a news item.

## Data behavior

`GET /assets/{asset_symbol}/detail` uses locally persisted fixture-ingestion records when they exist and deterministic fixture fallback otherwise. The frontend calls this endpoint first and computes the same lightweight response from bundled fixtures when the backend is unavailable. Unknown symbols return HTTP 404 from the API and are not fabricated by the local builder.

Filters cover minimum confidence, relation type, and returned-news limit. Related news uses deterministic ordering: high, medium, then low confidence; publication time descending; title ascending. Summary and breakdown counts reflect the complete filtered mapping set, while the limit affects returned rows.

## Alert candidate preview

The optional alert section reuses the existing rule evaluator for the selected asset. It is preview only, candidates are ephemeral, and no notifications are sent. There are no browser notification permissions, delivery channels, or background schedulers.

## Interpretation boundary

Asset Detail provides descriptive mapping context and provenance for development data. It is non-advisory and not investment advice. No external API calls, scraping, credentials, or secrets are introduced by this feature.