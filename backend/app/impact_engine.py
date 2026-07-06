from dataclasses import dataclass

from .fixtures import ASSETS
from .models import Confidence, Impact, NewsItem, RelationType


@dataclass(frozen=True)
class RuleImpact:
    symbol: str
    relation: RelationType
    confidence: Confidence
    explanation: str


RULES: dict[str, tuple[RuleImpact, ...]] = {
    "interest_rate": (
        RuleImpact("USDTRY", "currency", "high", "Policy-rate decisions are directly relevant to interest-rate differentials reflected in USD/TRY."),
        RuleImpact("XBANK", "sector", "high", "Interest rates are relevant to bank funding conditions and sector-level margins."),
        RuleImpact("XU100", "macro", "medium", "Domestic rate conditions have broad macro relevance for companies in the BIST 100."),
    ),
    "inflation": (
        RuleImpact("USDTRY", "macro", "high", "Inflation data is relevant to monetary conditions and the lira's macro backdrop."),
        RuleImpact("XU100", "macro", "medium", "Changes in consumer prices can affect costs and demand across listed companies."),
        RuleImpact("XAU", "indirect", "low", "Inflation and real-rate discussion can be indirectly relevant to gold markets."),
    ),
    "garanti_disclosure": (
        RuleImpact("GARAN", "direct", "high", "The disclosure was published by Garanti BBVA and directly concerns the company."),
        RuleImpact("XBANK", "sector", "medium", "A large bank's disclosure can provide context for the broader banking sector."),
    ),
    "oil": (
        RuleImpact("BRENT", "commodity", "high", "The supply update directly concerns conditions in the Brent oil market."),
        RuleImpact("THYAO", "indirect", "medium", "Fuel is a significant airline cost, making oil-market conditions indirectly relevant to THYAO."),
    ),
    "gold": (RuleImpact("XAU", "commodity", "high", "The report directly discusses gold and the macro variables commonly associated with it."),),
    "currency": (
        RuleImpact("USDTRY", "currency", "high", "The report directly covers the dollar-lira currency pair."),
        RuleImpact("EURTRY", "currency", "high", "The report directly covers the euro-lira currency pair."),
    ),
    "apple": (RuleImpact("AAPL", "direct", "high", "The platform announcement comes from Apple and is directly relevant to the company."),),
    "crypto": (
        RuleImpact("BTC", "crypto", "high", "The network report directly covers the Bitcoin ecosystem."),
        RuleImpact("ETH", "crypto", "high", "The network report directly covers the Ethereum ecosystem."),
    ),
}

ASSET_INDEX = {asset.symbol: asset for asset in ASSETS}


def map_news(news: NewsItem) -> list[Impact]:
    impacts: list[Impact] = []
    seen: set[str] = set()
    for tag in news.tags:
        for rule in RULES.get(tag, ()):
            if rule.symbol in seen:
                continue
            seen.add(rule.symbol)
            asset = ASSET_INDEX[rule.symbol]
            impacts.append(Impact(news_id=news.id, asset_symbol=asset.symbol, asset_name=asset.name, asset_type=asset.asset_type, relation_type=rule.relation, confidence=rule.confidence, explanation=rule.explanation))
    return impacts


def map_all_news(news_items: list[NewsItem]) -> list[Impact]:
    return [impact for item in news_items for impact in map_news(item)]
