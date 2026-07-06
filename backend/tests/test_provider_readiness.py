import socket

import pytest
from fastapi.testclient import TestClient

from app.db import connect
from app.ingestion.provider_stubs import (
    AlphaVantageProviderStub, FinnhubProviderStub, KapProviderStub, ProviderDisabledError,
)
from app.main import app


def test_provider_registry_endpoints() -> None:
    with TestClient(app) as client:
        providers = client.get("/providers")
        fixture = client.get("/providers/fixture")
        kap = client.get("/providers/kap_stub")
    assert providers.status_code == fixture.status_code == kap.status_code == 200
    assert [item["provider_name"] for item in providers.json()] == [
        "fixture", "kap_stub", "alpha_vantage_stub", "finnhub_stub",
    ]
    assert fixture.json()["execution_allowed"] is True
    assert fixture.json()["status"] == "enabled"
    assert kap.json()["execution_allowed"] is False
    assert kap.json()["requires_license_review"] is True


def test_provider_readiness_summary() -> None:
    with TestClient(app) as client:
        data = client.get("/providers/readiness").json()
    assert data["executable_providers"] == ["fixture"]
    assert data["blocked_providers"] == ["kap_stub", "alpha_vantage_stub", "finnhub_stub"]
    assert data["requires_terms_review_count"] == 3
    assert data["requires_credentials_count"] == 2


def test_fixture_remains_executable() -> None:
    with TestClient(app) as client:
        response = client.post("/ingestion/run", json={"provider": "fixture"})
    assert response.status_code == 200
    assert response.json()["inserted_count"] == 8


@pytest.mark.parametrize("provider_name", ["kap_stub", "alpha_vantage_stub", "finnhub_stub"])
def test_external_stubs_are_blocked_without_database_changes(provider_name, monkeypatch) -> None:
    def unexpected_network(*args, **kwargs):
        raise AssertionError("Network access was attempted")

    monkeypatch.setattr(socket, "create_connection", unexpected_network)
    with TestClient(app) as client:
        response = client.post("/ingestion/run", json={"provider": provider_name})
    assert response.status_code == 403
    assert "disabled pending authorization and terms review" in response.json()["detail"]
    with connect() as connection:
        assert connection.execute("SELECT COUNT(*) FROM news_items").fetchone()[0] == 0
        assert connection.execute("SELECT COUNT(*) FROM ingestion_runs").fetchone()[0] == 0


@pytest.mark.parametrize("stub", [KapProviderStub(), AlphaVantageProviderStub(), FinnhubProviderStub()])
def test_direct_stub_invocation_fails_closed(stub) -> None:
    with pytest.raises(ProviderDisabledError):
        stub.fetch_items()
