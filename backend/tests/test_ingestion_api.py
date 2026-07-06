from fastapi.testclient import TestClient

from app.main import app


def test_ingestion_endpoints_and_persisted_news(tmp_path, monkeypatch) -> None:
    monkeypatch.setenv("MARKET_IMPACT_DB_PATH", str(tmp_path / "api.db"))
    with TestClient(app) as client:
        initial = client.get("/ingestion/status")
        assert initial.status_code == 200
        assert initial.json()["status"] == "never_run"

        first = client.post("/ingestion/run", json={"provider": "fixture"})
        assert first.status_code == 200
        assert first.json()["inserted_count"] == 8

        second = client.post("/ingestion/run", json={"provider": "fixture"})
        assert second.status_code == 200
        assert second.json()["duplicate_count"] == 8

        assert client.get("/ingestion/status").json()["provider_name"] == "fixture"
        assert len(client.get("/ingestion/runs").json()) == 2
        news = client.get("/news").json()
        assert len(news) == 8
        assert all(item["provenance_status"] == "fixture" for item in news)


def test_non_fixture_provider_is_rejected(tmp_path, monkeypatch) -> None:
    monkeypatch.setenv("MARKET_IMPACT_DB_PATH", str(tmp_path / "api.db"))
    with TestClient(app) as client:
        assert client.post("/ingestion/run", json={"provider": "external"}).status_code == 400
