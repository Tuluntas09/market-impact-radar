# Provenance Model

- `source_name`: human-readable publisher or fixture source.
- `source_type`: integration category, currently `local_fixture`.
- `external_id`: provider-issued identity when available.
- `url`: original source URL when available.
- `fetched_at`: time the provider item was obtained.
- `published_at`: source publication time.
- `raw_hash`: SHA-256 of the stable raw provider payload.
- `content_hash`: SHA-256 of normalized title, summary, and publication time.
- `provenance_status`: `fixture`, `licensed_provider_pending`, `official_source_pending`, or `unknown`.
- `license_note`: source-specific usage boundary carried with the record.

Fixture records use status `fixture` and the note “Local deterministic fixture data for development only.” Hashes support audit and deduplication; they are not a substitute for source authorization.

## Attribution readiness

Provider-level attribution and redistribution flags remain static registry metadata in v0.4B. Item-level provenance continues to store source identity, URL, hashes, status, and license note. No schema extension is needed until an authorized source defines its approved attribution fields.
