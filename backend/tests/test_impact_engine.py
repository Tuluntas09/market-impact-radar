from app.fixtures import NEWS_ITEMS
from app.impact_engine import map_news


def impacts_for(news_id: str):
    news = next(item for item in NEWS_ITEMS if item.id == news_id)
    return {impact.asset_symbol: impact for impact in map_news(news)}


def test_interest_rate_maps_currency_and_banking_sector() -> None:
    impacts = impacts_for("n1")
    assert impacts["USDTRY"].relation_type == "currency"
    assert impacts["XBANK"].relation_type == "sector"


def test_oil_maps_direct_commodity_and_indirect_airline() -> None:
    impacts = impacts_for("n4")
    assert impacts["BRENT"].relation_type == "commodity"
    assert impacts["THYAO"].relation_type == "indirect"


def test_crypto_maps_bitcoin_and_ethereum() -> None:
    assert {"BTC", "ETH"}.issubset(impacts_for("n8"))
