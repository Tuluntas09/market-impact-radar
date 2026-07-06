import pytest


@pytest.fixture(autouse=True)
def isolated_database(tmp_path, monkeypatch):
    """Give every test a unique SQLite path, including legacy endpoint tests."""
    path = tmp_path / "isolated.db"
    monkeypatch.setenv("MARKET_IMPACT_DB_PATH", str(path))
    return path
