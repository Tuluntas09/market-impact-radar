from app.db import connect
from app.ingestion.fixture_provider import FixtureNewsProvider
from app.ingestion.service import IngestionService


def test_provenance_is_persisted(tmp_path) -> None:
    database = tmp_path / "radar.db"
    IngestionService(database).run(FixtureNewsProvider())
    with connect(database) as connection:
        row = connection.execute("SELECT * FROM news_items ORDER BY external_id LIMIT 1").fetchone()
    assert row["source_name"]
    assert row["source_type"] == "local_fixture"
    assert row["external_id"]
    assert row["url"].startswith("https://fixtures.local/")
    assert row["fetched_at"]
    assert row["provenance_status"] == "fixture"
    assert row["license_note"] == "Local deterministic fixture data for development only."
