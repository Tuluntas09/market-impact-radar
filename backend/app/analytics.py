from collections import Counter, defaultdict
from typing import Any

from .db import utc_now
from .models import Asset, Impact, NewsItem

ASSET_SECTORS = {
    "XU100": "Broad market", "XBANK": "Banking", "GARAN": "Banking", "AKBNK": "Banking",
    "THYAO": "Transportation", "AAPL": "Technology", "TSLA": "Automotive",
}


def _breakdown(counter: Counter[str], key: str) -> list[dict[str, Any]]:
    return [{key: label, "impact_count": count} for label, count in sorted(counter.items(), key=lambda item: (-item[1], item[0]))]


def build_impact_map(
    news_items: list[NewsItem], impacts: list[Impact], assets: list[Asset], data_source_state: str,
    *, asset_type: str | None = None, relation_type: str | None = None,
    confidence: str | None = None, asset_symbol: str | None = None, limit: int = 10,
) -> dict[str, Any]:
    symbol_filter = asset_symbol.strip().upper() if asset_symbol else None
    filtered = [impact for impact in impacts if
        (asset_type is None or impact.asset_type == asset_type)
        and (relation_type is None or impact.relation_type == relation_type)
        and (confidence is None or impact.confidence == confidence)
        and (symbol_filter is None or impact.asset_symbol.upper() == symbol_filter)]

    news_index = {item.id: item for item in news_items}
    known_symbols = {asset.symbol for asset in assets}
    by_asset: dict[str, list[Impact]] = defaultdict(list)
    by_news: dict[str, list[Impact]] = defaultdict(list)
    for impact in filtered:
        by_asset[impact.asset_symbol].append(impact)
        by_news[impact.news_id].append(impact)

    top_assets = []
    for symbol, asset_impacts in by_asset.items():
        latest_news = max((news_index[impact.news_id] for impact in asset_impacts if impact.news_id in news_index), key=lambda item: (item.published_at, item.id), default=None)
        confidence_counts = Counter(impact.confidence for impact in asset_impacts)
        top_assets.append({
            "asset_symbol": symbol, "asset_name": asset_impacts[0].asset_name,
            "asset_type": asset_impacts[0].asset_type,
            "sector": ASSET_SECTORS.get(symbol) if symbol in known_symbols else None,
            "impact_count": len(asset_impacts), "high_confidence_count": confidence_counts["high"],
            "medium_confidence_count": confidence_counts["medium"], "low_confidence_count": confidence_counts["low"],
            "relation_types": sorted({impact.relation_type for impact in asset_impacts}),
            "latest_news_title": latest_news.title if latest_news else None,
            "latest_published_at": latest_news.published_at if latest_news else None,
        })
    top_assets.sort(key=lambda item: (-item["impact_count"], -item["high_confidence_count"], item["asset_symbol"]))

    asset_type_counts = Counter(impact.asset_type for impact in filtered)
    relation_counts = Counter(impact.relation_type for impact in filtered)
    confidence_counts = Counter(impact.confidence for impact in filtered)
    sector_counts = Counter(ASSET_SECTORS[impact.asset_symbol] for impact in filtered if impact.asset_symbol in ASSET_SECTORS)

    contributor_news = [news_index[news_id] for news_id in by_news if news_id in news_index]
    contributor_news.sort(key=lambda item: (item.published_at, item.id), reverse=True)
    recent_contributors = [{
        "news_id": item.id, "title": item.title, "source_name": item.source,
        "published_at": item.published_at,
        "asset_symbols": sorted({impact.asset_symbol for impact in by_news[item.id]}),
    } for item in contributor_news[:limit]]

    return {
        "generated_at": utc_now(), "data_source_state": data_source_state,
        "total_news_count": len(by_news), "total_impact_count": len(filtered),
        "top_assets": top_assets[:limit],
        "asset_type_breakdown": _breakdown(asset_type_counts, "asset_type"),
        "sector_breakdown": _breakdown(sector_counts, "sector"),
        "relation_type_breakdown": _breakdown(relation_counts, "relation_type"),
        "confidence_breakdown": _breakdown(confidence_counts, "confidence"),
        "recent_contributors": recent_contributors,
    }
