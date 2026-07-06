from fastapi.testclient import TestClient

from app.alerts.rules import REASONS
from app.compliance import is_compliant
from app.main import app

ALL_RULES = [
    "high_confidence_watchlist_match", "medium_confidence_direct_match",
    "macro_currency_watchlist_match", "commodity_watchlist_match",
    "crypto_watchlist_match", "company_disclosure_watchlist_match",
]


def preview(client, symbols, rules=ALL_RULES, confidence="medium", limit=20):
    return client.post("/alerts/preview", json={
        "tracked_asset_symbols": symbols, "enabled_rules": rules,
        "min_confidence": confidence, "limit": limit,
    })


def test_preview_before_ingestion_uses_fixture_fallback() -> None:
    with TestClient(app) as client:
        response = preview(client, ["USDTRY", "GARAN", "BTC"])
    assert response.status_code == 200
    data = response.json()
    assert data["data_source_state"] == "fixture_fallback"
    assert data["tracked_asset_count"] == 3
    assert data["candidate_count"] == 5


def test_preview_after_ingestion_uses_persisted_data() -> None:
    with TestClient(app) as client:
        client.post("/ingestion/run", json={"provider": "fixture"})
        data = preview(client, ["BTC"]).json()
    assert data["data_source_state"] == "persisted"
    assert data["candidate_count"] == 1
    assert data["candidates"][0]["provenance_status"] == "fixture"


def test_empty_and_unknown_watchlists_return_no_candidates() -> None:
    with TestClient(app) as client:
        assert preview(client, []).json()["candidate_count"] == 0
        assert preview(client, ["UNKNOWN"]).json()["candidate_count"] == 0


def test_high_confidence_rule() -> None:
    with TestClient(app) as client:
        data = preview(client, ["USDTRY"], ["high_confidence_watchlist_match"]).json()
    assert data["candidate_count"] == 3
    assert all(item["matched_rules"] == ["high_confidence_watchlist_match"] for item in data["candidates"])


def test_medium_direct_and_company_disclosure_rules() -> None:
    with TestClient(app) as client:
        direct = preview(client, ["GARAN"], ["medium_confidence_direct_match"]).json()
        disclosure = preview(client, ["GARAN"], ["company_disclosure_watchlist_match"]).json()
    assert direct["candidate_count"] == 1
    assert disclosure["candidate_count"] == 1


def test_macro_currency_rule() -> None:
    with TestClient(app) as client:
        data = preview(client, ["USDTRY"], ["macro_currency_watchlist_match"]).json()
    assert data["candidate_count"] == 1
    assert data["candidates"][0]["relation_type"] == "macro"


def test_commodity_and_crypto_rules() -> None:
    with TestClient(app) as client:
        commodity = preview(client, ["XAU"], ["commodity_watchlist_match"], "low").json()
        crypto = preview(client, ["BTC", "ETH"], ["crypto_watchlist_match"]).json()
    assert commodity["candidate_count"] == 2
    assert crypto["candidate_count"] == 2


def test_min_confidence_enabled_rules_and_limit() -> None:
    with TestClient(app) as client:
        low = preview(client, ["XAU"], ALL_RULES, "low").json()
        high = preview(client, ["XAU"], ALL_RULES, "high").json()
        limited = preview(client, ["USDTRY", "GARAN", "BTC"], ALL_RULES, "medium", 2).json()
    assert low["candidate_count"] == 2
    assert high["candidate_count"] == 1
    assert limited["candidate_count"] == 2


def test_sorting_is_deterministic() -> None:
    with TestClient(app) as client:
        candidates = preview(client, ["USDTRY", "GARAN", "BTC"]).json()["candidates"]
    keys = [(item["published_at"], item["asset_symbol"], item["title"]) for item in candidates]
    assert keys == [
        ("2026-07-05T08:30:00Z", "USDTRY", "Central bank keeps policy rate unchanged"),
        ("2026-07-05T07:45:00Z", "USDTRY", "Consumer inflation data released"),
        ("2026-07-04T16:20:00Z", "GARAN", "Garanti BBVA publishes quarterly disclosure"),
        ("2026-07-04T09:00:00Z", "USDTRY", "Currency markets digest regional data"),
        ("2026-07-03T13:15:00Z", "BTC", "Crypto network activity report published"),
    ]


def test_alert_reasons_are_compliant_and_existing_endpoints_work() -> None:
    assert all(is_compliant(reason) for reason in REASONS.values())
    with TestClient(app) as client:
        for path in ["/health", "/news", "/assets", "/impacts", "/analytics/impact-map", "/providers", "/providers/readiness"]:
            assert client.get(path).status_code == 200
