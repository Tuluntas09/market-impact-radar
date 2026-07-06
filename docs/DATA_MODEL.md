# Data Model

## Persistent records

SQLite stores canonical news items, the deterministic asset catalog, news-to-asset impact mappings, and ingestion-run audits. Watchlist symbols remain in versioned browser localStorage; no user or authentication table exists.

## Computed responses

Impact Map analytics are computed rather than persisted. They contain source state, filtered totals, descriptive breakdowns, asset summaries, and contributor news.

## Alert candidate (ephemeral)

A candidate contains news and source identity, asset and relation fields, confidence, matched rule IDs, a neutral reason, and provenance status. Preview metadata contains source state and tracked/candidate counts. Neither candidates nor rule selections are persisted. Counts describe matching dataset rows; they are not rankings or investment advice.

## Alert rule metadata

`GET /alerts/rules` returns six definitions with stable IDs, labels, neutral descriptions, default state, applicable relation and asset types, supported confidence, and a preview-only flag. The frontend consumes this metadata when available and carries equivalent local metadata for offline fallback. Unknown request IDs fail validation with HTTP 422. An empty `enabled_rules` list is valid and produces zero candidates.

There is no notification record, subscription record, delivery record, scheduler state, or browser permission state. No notifications are sent.
## Asset Detail response

Asset Detail is computed and not persisted. It contains generation and source state, catalog metadata, filtered mapping totals, confidence and relation breakdowns, deterministically ordered related news, provenance labels, and an optional ephemeral alert preview. The `limit` controls returned news and preview rows while summary counts describe the complete filtered set.