from fastapi.testclient import TestClient

from app.main import app


def test_read_endpoints_before_and_after_ingestion() -> None:
    with TestClient(app) as client:
        before_news = client.get("/news").json()
        assert len(before_news) == 8
        assert len(client.get("/assets").json()) == 13
        assert len(client.get("/impacts").json()) == 16
        assert all(item["provenance_status"] == "fixture" for item in before_news)

        assert client.post("/ingestion/run", json={"provider": "fixture"}).status_code == 200

        after_news = client.get("/news").json()
        assert len(after_news) == 8
        assert len(client.get("/assets").json()) == 13
        assert len(client.get("/impacts").json()) == 16
        assert all(item["source_type"] == "local_fixture" for item in after_news)
        assert len(client.get("/impacts?asset_symbol=USDTRY").json()) == 3
        assert len(client.get("/news?asset_symbol=USDTRY").json()) == 3


def test_status_shape_and_run_ordering() -> None:
    expected = {"provider_name", "started_at", "finished_at", "status", "fetched_count",
                "inserted_count", "updated_count", "duplicate_count", "error_count", "message"}
    with TestClient(app) as client:
        empty = client.get("/ingestion/status").json()
        assert expected.issubset(empty)
        assert empty["status"] == "never_run"

        first = client.post("/ingestion/run", json={"provider": "fixture"}).json()
        assert client.get("/ingestion/status").json()["inserted_count"] == 8
        second = client.post("/ingestion/run", json={"provider": "fixture"}).json()
        status = client.get("/ingestion/status").json()
        assert status["duplicate_count"] == 8
        assert expected.issubset(first) and expected.issubset(second)
        runs = client.get("/ingestion/runs").json()
        assert [run["id"] for run in runs] == sorted((run["id"] for run in runs), reverse=True)
