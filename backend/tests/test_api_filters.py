from app.main import filtered_impacts, news


def test_impacts_filter_by_asset_symbol() -> None:
    filtered = filtered_impacts("usdtry")
    assert filtered
    assert {impact.asset_symbol for impact in filtered} == {"USDTRY"}


def test_news_filter_by_asset_symbol() -> None:
    filtered = news("USDTRY")
    assert {item.id for item in filtered} == {"n1", "n2", "n6"}


def test_unknown_asset_returns_empty_lists() -> None:
    assert filtered_impacts("UNKNOWN") == []
    assert news("UNKNOWN") == []
