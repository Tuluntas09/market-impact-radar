# Provider Readiness

v0.4B introduces a static provider registry and fail-closed adapter boundary.

- `fixture` is enabled and is the only executable provider.
- `kap_stub`, `alpha_vantage_stub`, and `finnhub_stub` are disabled pending authorization, terms review, and implementation.
- No external API requests, endpoint configuration, credential reads, or scraping code exists.
- A future provider requires legal authorization plus an implemented and tested adapter before its execution flag can change.

Registry metadata records provider identity, source type, status, execution permission, content capabilities, credential and license-review requirements, attribution, redistribution restrictions, and explanatory notes. Status metadata is informational; `execution_allowed` is the enforcement gate.

Disabled stub classes fail immediately if invoked directly. The ingestion endpoint checks the registry before constructing a provider, so blocked requests cannot reach ingestion or create successful audit runs.
