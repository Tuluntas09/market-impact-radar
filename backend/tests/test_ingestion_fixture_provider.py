from app.compliance import is_compliant
from app.ingestion.fixture_provider import FixtureNewsProvider


def test_fixture_provider_is_deterministic_and_compliant() -> None:
    provider = FixtureNewsProvider()
    first = provider.fetch_items()
    second = provider.fetch_items()
    assert first == second
    assert len(first) == 8
    assert all(is_compliant(f"{item.title} {item.summary}") for item in first)
    assert provider.provenance_status == "fixture"
