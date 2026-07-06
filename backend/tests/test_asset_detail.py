from fastapi.testclient import TestClient
from app.main import app


def detail(client, query=""):
    response = client.get(f"/assets/USDTRY/detail{query}")
    assert response.status_code == 200
    return response.json()


def test_detail_before_ingestion_uses_fixture_fallback():
    with TestClient(app) as client: body = detail(client)
    assert body["data_source_state"] == "fixture_fallback"
    assert body["asset"]["symbol"] == "USDTRY"
    assert body["summary"]["impact_count"] == 3
    assert body["alert_preview"] is None


def test_detail_after_ingestion_uses_persisted_data():
    with TestClient(app) as client:
        assert client.post("/ingestion/run", json={"provider": "fixture"}).status_code == 200
        body = detail(client)
    assert body["data_source_state"] == "persisted"
    assert body["summary"]["related_news_count"] == 3


def test_unknown_asset_returns_404():
    with TestClient(app) as client: response = client.get("/assets/UNKNOWN/detail")
    assert response.status_code == 404
    assert "not available" in response.json()["detail"]


def test_min_confidence_relation_type_and_limit_filters():
    with TestClient(app) as client:
        assert detail(client, "?min_confidence=high")["summary"]["impact_count"] == 3
        macro = detail(client, "?relation_type=macro")
        limited = detail(client, "?limit=1")
    assert macro["summary"]["impact_count"] == 1
    assert macro["relation_type_breakdown"] == [{"relation_type": "macro", "impact_count": 1}]
    assert len(limited["related_news"]) == 1
    assert limited["summary"]["impact_count"] == 3


def test_breakdowns_and_sorting_are_deterministic():
    with TestClient(app) as client: body = detail(client)
    assert body["confidence_breakdown"] == [{"confidence": "high", "impact_count": 3}]
    assert body["relation_type_breakdown"] == [{"relation_type": "currency", "impact_count": 2}, {"relation_type": "macro", "impact_count": 1}]
    assert [item["news_id"] for item in body["related_news"]] == ["n1", "n2", "n6"]


def test_alert_preview_can_be_included_or_omitted():
    with TestClient(app) as client:
        included = detail(client, "?include_alert_preview=true")
        omitted = detail(client, "?include_alert_preview=false")
    assert included["alert_preview"]["candidate_count"] == 3
    assert omitted["alert_preview"] is None


def test_existing_endpoints_remain_available():
    with TestClient(app) as client:
        for path in ("/health", "/news", "/assets", "/impacts", "/analytics/impact-map", "/providers", "/providers/readiness", "/alerts/rules"):
            assert client.get(path).status_code == 200