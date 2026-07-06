from fastapi.testclient import TestClient

from app.main import app


def as_map(items, key):
    return {item[key]: item["impact_count"] for item in items}


def test_impact_map_before_ingestion_uses_fixture_fallback() -> None:
    with TestClient(app) as client:
        response = client.get("/analytics/impact-map")
    assert response.status_code == 200
    data = response.json()
    assert data["data_source_state"] == "fixture_fallback"
    assert data["total_news_count"] == 8
    assert data["total_impact_count"] == 16
    assert [item["asset_symbol"] for item in data["top_assets"][:4]] == ["USDTRY", "XAU", "XBANK", "XU100"]


def test_breakdowns_are_correct() -> None:
    with TestClient(app) as client:
        data = client.get("/analytics/impact-map").json()
    assert as_map(data["asset_type_breakdown"], "asset_type") == {
        "currency": 4, "commodity": 3, "equity": 3, "crypto": 2, "index": 2, "sector_index": 2,
    }
    assert as_map(data["relation_type_breakdown"], "relation_type")["macro"] == 3
    assert as_map(data["confidence_breakdown"], "confidence") == {"high": 11, "medium": 4, "low": 1}
    assert as_map(data["sector_breakdown"], "sector")["Banking"] == 3


def test_impact_map_after_ingestion_uses_persisted_records() -> None:
    with TestClient(app) as client:
        client.post("/ingestion/run", json={"provider": "fixture"})
        data = client.get("/analytics/impact-map").json()
        assert data["data_source_state"] == "persisted"
        assert data["total_impact_count"] == 16
        assert client.get("/news").status_code == 200
        assert client.get("/impacts").status_code == 200


def test_asset_symbol_filter() -> None:
    with TestClient(app) as client:
        data = client.get("/analytics/impact-map?asset_symbol=usdtry").json()
    assert data["total_impact_count"] == 3
    assert [item["asset_symbol"] for item in data["top_assets"]] == ["USDTRY"]


def test_relation_type_filter() -> None:
    with TestClient(app) as client:
        data = client.get("/analytics/impact-map?relation_type=macro").json()
    assert data["total_impact_count"] == 3
    assert as_map(data["relation_type_breakdown"], "relation_type") == {"macro": 3}


def test_confidence_filter() -> None:
    with TestClient(app) as client:
        data = client.get("/analytics/impact-map?confidence=low").json()
    assert data["total_impact_count"] == 1
    assert as_map(data["confidence_breakdown"], "confidence") == {"low": 1}


def test_asset_type_and_limit_filters() -> None:
    with TestClient(app) as client:
        data = client.get("/analytics/impact-map?asset_type=currency&limit=1").json()
    assert data["total_impact_count"] == 4
    assert len(data["top_assets"]) == 1
    assert len(data["recent_contributors"]) == 1
