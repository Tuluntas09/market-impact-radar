from dataclasses import replace

from app.db import connect
from app.ingestion.dedup import find_duplicate
from app.ingestion.fixture_provider import FixtureNewsProvider
from app.ingestion.normalizer import normalize_item
from app.ingestion.service import IngestionService


def test_url_external_id_and_content_hash_deduplication(tmp_path) -> None:
    database = tmp_path / "dedup.db"
    provider = FixtureNewsProvider()
    raw = provider.fetch_items()[0]
    IngestionService(database).run(provider)

    url_match = normalize_item(replace(raw, external_id="different", title="Different title"), provider)
    external_match = normalize_item(replace(raw, url=None, title="Different title"), provider)
    content_match = normalize_item(replace(raw, url=None, external_id=None), provider)

    with connect(database) as connection:
        assert find_duplicate(connection, url_match)["url"] == raw.url
        assert find_duplicate(connection, external_match)["external_id"] == raw.external_id
        assert find_duplicate(connection, content_match)["content_hash"] == content_match.content_hash
