from fastapi.testclient import TestClient

from app.alerts.models import DEFAULT_RULES
from app.alerts.rules import alert_rule_metadata
from app.compliance import is_compliant
from app.main import app


def request_body(enabled_rules):
    return {
        "tracked_asset_symbols": ["USDTRY", "GARAN", "BTC"],
        "enabled_rules": enabled_rules,
        "min_confidence": "medium",
        "limit": 20,
    }


def test_alert_rules_endpoint_returns_shared_metadata() -> None:
    with TestClient(app) as client:
        response = client.get("/alerts/rules")
    assert response.status_code == 200
    rules = response.json()
    assert [rule["id"] for rule in rules] == DEFAULT_RULES
    assert all(rule["preview_only"] is True for rule in rules)
    assert all(rule["default_enabled"] is True for rule in rules)


def test_all_metadata_rule_ids_are_accepted_by_preview() -> None:
    with TestClient(app) as client:
        response = client.post("/alerts/preview", json=request_body([rule["id"] for rule in alert_rule_metadata()]))
    assert response.status_code == 200
    assert response.json()["candidate_count"] == 5


def test_unknown_rule_id_is_rejected_consistently() -> None:
    with TestClient(app) as client:
        response = client.post("/alerts/preview", json=request_body(["unknown_rule"]))
    assert response.status_code == 422


def test_empty_enabled_rules_returns_zero_candidates() -> None:
    with TestClient(app) as client:
        response = client.post("/alerts/preview", json=request_body([]))
    assert response.status_code == 200
    assert response.json()["candidate_count"] == 0


def test_rule_metadata_is_neutral_and_compliant() -> None:
    for rule in alert_rule_metadata():
        assert rule["label"]
        assert rule["description"]
        assert is_compliant(f'{rule["label"]} {rule["description"]}')
        assert rule["min_confidence_supported"] in {"high", "medium", "low"}
