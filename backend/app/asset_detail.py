from collections import Counter
from typing import Any

from .alerts.models import DEFAULT_RULES
from .alerts.rules import CONFIDENCE_PRIORITY
from .alerts.service import preview_alerts
from .analytics import ASSET_SECTORS
from .db import utc_now
from .models import Asset, Impact, NewsItem

ASSET_DETAILS = {
    "XU100": {"country": "TR", "aliases": ["BIST 100"]}, "XBANK": {"country": "TR", "aliases": ["BIST Banking"]},
    "USDTRY": {"country": "TR", "aliases": ["USD/TRY", "dollar lira"]}, "EURTRY": {"country": "TR", "aliases": ["EUR/TRY", "euro lira"]},
    "XAU": {"country": None, "aliases": ["Gold"]}, "BRENT": {"country": None, "aliases": ["Brent Oil"]},
    "BTC": {"country": None, "aliases": ["Bitcoin"]}, "ETH": {"country": None, "aliases": ["Ethereum"]},
    "THYAO": {"country": "TR", "aliases": ["Turkish Airlines"]}, "GARAN": {"country": "TR", "aliases": ["Garanti BBVA"]},
    "AKBNK": {"country": "TR", "aliases": ["Akbank"]}, "AAPL": {"country": "US", "aliases": ["Apple"]},
    "TSLA": {"country": "US", "aliases": ["Tesla"]},
}


def build_asset_detail(asset: Asset, news_items: list[NewsItem], impacts: list[Impact], data_source_state: str, *,
                       include_alert_preview: bool = False, min_confidence: str = "low",
                       relation_type: str | None = None, limit: int = 20) -> dict[str, Any]:
    minimum = CONFIDENCE_PRIORITY[min_confidence]
    filtered = [impact for impact in impacts if impact.asset_symbol.upper() == asset.symbol.upper()
                and CONFIDENCE_PRIORITY[impact.confidence] >= minimum
                and (relation_type is None or impact.relation_type == relation_type)]
    news_index = {item.id: item for item in news_items}
    records = [(impact, news_index[impact.news_id]) for impact in filtered if impact.news_id in news_index]
    records.sort(key=lambda pair: pair[1].title)
    records.sort(key=lambda pair: pair[1].published_at, reverse=True)
    records.sort(key=lambda pair: CONFIDENCE_PRIORITY[pair[0].confidence], reverse=True)
    confidence_counts = Counter(impact.confidence for impact, _ in records)
    relation_counts = Counter(impact.relation_type for impact, _ in records)
    related_news = [{"news_id": news.id, "title": news.title, "summary": news.summary, "source_name": news.source,
                     "published_at": news.published_at, "provenance_status": news.provenance_status or ("fixture" if data_source_state == "fixture_fallback" else "unknown"),
                     "relation_type": impact.relation_type, "confidence": impact.confidence, "explanation": impact.explanation}
                    for impact, news in records[:limit]]
    detail = ASSET_DETAILS.get(asset.symbol, {})
    response = {
        "generated_at": utc_now(), "data_source_state": data_source_state,
        "asset": {"symbol": asset.symbol, "name": asset.name, "asset_type": asset.asset_type,
                  "country": detail.get("country"), "sector": ASSET_SECTORS.get(asset.symbol), "aliases": detail.get("aliases", [asset.name])},
        "summary": {"related_news_count": len({news.id for _, news in records}), "impact_count": len(records),
                    "high_confidence_count": confidence_counts["high"], "medium_confidence_count": confidence_counts["medium"],
                    "low_confidence_count": confidence_counts["low"], "relation_types": sorted(relation_counts),
                    "latest_published_at": max((news.published_at for _, news in records), default=None)},
        "confidence_breakdown": [{"confidence": level, "impact_count": confidence_counts[level]} for level in ("high", "medium", "low") if confidence_counts[level]],
        "relation_type_breakdown": [{"relation_type": name, "impact_count": count} for name, count in sorted(relation_counts.items(), key=lambda item: (-item[1], item[0]))],
        "related_news": related_news, "alert_preview": None,
    }
    if include_alert_preview:
        response["alert_preview"] = preview_alerts(news_items, [impact for impact, _ in records], [asset.symbol], DEFAULT_RULES, min_confidence, limit, data_source_state)
    return response