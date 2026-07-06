# Alert Rules Preview

Alert Preview is preview only and does not send notifications. It derives temporary candidates from the user's browser-local tracked assets and existing news-to-asset mappings.

## Shared rule metadata

The six rules are deterministic. `GET /alerts/rules` exposes stable IDs, labels, neutral descriptions, defaults, applicable mapping types, supported confidence, and the preview-only flag. The frontend uses backend metadata when available and equivalent local rule metadata when offline.

A candidate records the matching asset, relation type, confidence, matched rules, provenance, and a neutral explanation. Candidates are never persisted. Unknown rule IDs return HTTP 422; an empty `enabled_rules` list is valid and returns zero candidates.

## Interpretation boundary

Candidate count describes how many current mappings satisfy selected preview rules and the confidence threshold. It is not an investment ranking or investment advice. Matched rules explain relevance to a tracked asset; they do not imply urgency or required action. The feature is descriptive and non-advisory.

## Offline parity and exclusions

The local API uses persisted mappings when available and deterministic fixtures otherwise. If the backend is unavailable, the frontend evaluates the same rules over bundled fixtures. `npm run test:parity` checks metadata, evaluator coverage, ordering, matched rules, fixture results, and duplicate prevention across both implementations.

There are no browser notification permissions, service-worker notification code, delivery integrations, schedulers, external API calls, scraping implementations, secrets, or credentials. No notifications are sent.
## Asset Detail integration

When explicitly requested, Asset Detail calls the existing preview evaluator for one tracked symbol and returns ephemeral candidates alongside the mapping summary. Omitting the option returns `alert_preview: null`. The frontend detail page requests the section for descriptive context. No candidates are persisted and no notifications are sent.