# Ingestion Pipeline

1. **Provider fetch:** a provider returns raw source-shaped items. v0.3 supports only the deterministic fixture provider.
2. **Normalization:** whitespace, language, dates, source fields, and canonical hashes are produced.
3. **Provenance:** source identity, external identity, URL, timestamps, status, and license note are retained.
4. **Deduplication:** URL is checked first, then source plus external ID, then content hash.
5. **Storage:** canonical news and an ingestion-run audit summary are written to SQLite.
6. **Impact mapping:** the existing deterministic rule engine maps stored tags to relevant assets and persists explanations.
7. **API exposure:** news, impacts, ingestion history, and latest status are served through FastAPI.

The pipeline has no scheduler, queue, scraper, secret, or external network dependency.

Repeated runs are observable as separate, newest-first audit records. A duplicate-only run reports zero inserts and the duplicate count without changing canonical news.

## Provider selection

Before fetch, the API checks registry execution permission. Only the fixture factory is reachable in v0.4B. Blocked providers return a non-server error before an ingestion run or database write is created.
