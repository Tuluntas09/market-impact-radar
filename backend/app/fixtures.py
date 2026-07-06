from .models import Asset, NewsItem

ASSETS = [
    Asset(symbol="XU100", name="BIST 100", asset_type="index"),
    Asset(symbol="XBANK", name="BIST Bankacılık", asset_type="sector_index"),
    Asset(symbol="USDTRY", name="USD/TRY", asset_type="currency"),
    Asset(symbol="EURTRY", name="EUR/TRY", asset_type="currency"),
    Asset(symbol="XAU", name="Gold", asset_type="commodity"),
    Asset(symbol="BRENT", name="Brent Oil", asset_type="commodity"),
    Asset(symbol="BTC", name="Bitcoin", asset_type="crypto"),
    Asset(symbol="ETH", name="Ethereum", asset_type="crypto"),
    Asset(symbol="THYAO", name="Türk Hava Yolları", asset_type="equity"),
    Asset(symbol="GARAN", name="Garanti BBVA", asset_type="equity"),
    Asset(symbol="AKBNK", name="Akbank", asset_type="equity"),
    Asset(symbol="AAPL", name="Apple", asset_type="equity"),
    Asset(symbol="TSLA", name="Tesla", asset_type="equity"),
]

NEWS_ITEMS = [
    NewsItem(id="n1", source="Central Bank Bulletin", published_at="2026-07-05T08:30:00Z", title="Central bank keeps policy rate unchanged", summary="The policy committee maintained its benchmark interest rate and emphasized data-dependent decisions.", category="Central bank", tags=["interest_rate"]),
    NewsItem(id="n2", source="Statistics Desk", published_at="2026-07-05T07:45:00Z", title="Consumer inflation data released", summary="The latest consumer price report describes changes across housing, food, and transport components.", category="Inflation", tags=["inflation"]),
    NewsItem(id="n3", source="Company Disclosure", published_at="2026-07-04T16:20:00Z", title="Garanti BBVA publishes quarterly disclosure", summary="The bank reported quarterly operating and balance-sheet information through its public disclosure channel.", category="Company", tags=["garanti_disclosure"]),
    NewsItem(id="n4", source="Energy Wire", published_at="2026-07-04T14:05:00Z", title="Oil supply update draws attention to Brent", summary="An updated supply statement highlights production conditions and transport costs in global energy markets.", category="Energy", tags=["oil"]),
    NewsItem(id="n5", source="Commodities Desk", published_at="2026-07-04T11:10:00Z", title="Gold market tracks real-rate discussion", summary="Gold market coverage focuses on real interest rates and currency conditions.", category="Commodities", tags=["gold"]),
    NewsItem(id="n6", source="FX Monitor", published_at="2026-07-04T09:00:00Z", title="Currency markets digest regional data", summary="Foreign-exchange markets reflect updated macroeconomic data in dollar and euro pairs against the lira.", category="Currency", tags=["currency"]),
    NewsItem(id="n7", source="Technology Ledger", published_at="2026-07-03T18:35:00Z", title="Apple details new device platform", summary="Apple outlined platform changes and an updated developer release schedule.", category="Technology", tags=["apple"]),
    NewsItem(id="n8", source="Digital Assets Brief", published_at="2026-07-03T13:15:00Z", title="Crypto network activity report published", summary="A network report summarizes recent activity across Bitcoin and Ethereum ecosystems.", category="Crypto", tags=["crypto"]),
]
