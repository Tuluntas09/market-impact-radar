from app.db import connect
from app.ingestion.fixture_provider import FixtureNewsProvider
from app.ingestion.service import IngestionService


def test_second_ingestion_does_not_duplicate_records(tmp_path) -> None:
    database = tmp_path / "radar.db"
    service = IngestionService(database)
    first = service.run(FixtureNewsProvider())
    second = service.run(FixtureNewsProvider())
    assert first.inserted_count == 8
    assert first.duplicate_count == 0
    assert second.inserted_count == 0
    assert second.duplicate_count == 8
    with connect(database) as connection:
        assert connection.execute("SELECT COUNT(*) FROM news_items").fetchone()[0] == 8
        assert connection.execute("SELECT COUNT(*) FROM ingestion_runs").fetchone()[0] == 2
        assert connection.execute("SELECT COUNT(*) FROM news_asset_impacts").fetchone()[0] == 16
