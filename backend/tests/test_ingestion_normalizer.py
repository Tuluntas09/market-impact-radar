from app.ingestion.fixture_provider import FixtureNewsProvider
from app.ingestion.normalizer import normalize_item


def test_normalizer_creates_stable_canonical_fields() -> None:
    provider = FixtureNewsProvider()
    raw = provider.fetch_items()[0]
    first = normalize_item(raw, provider)
    second = normalize_item(raw, provider)
    assert first == second
    assert len(first.raw_hash) == 64
    assert len(first.content_hash) == 64
    assert first.provenance_status == "fixture"
    assert first.license_note == "Local deterministic fixture data for development only."
    assert first.external_id and first.source_name and first.published_at and first.fetched_at
