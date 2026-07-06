from datetime import datetime
from typing import Any
from ..db import utc_now
from ..models import Impact, NewsItem
from .models import AlertRuleName
from .rules import CONFIDENCE_PRIORITY, matching_rules, reason_for


def _published_timestamp(value: str) -> float:
    return datetime.fromisoformat(value.replace("Z", "+00:00")).timestamp()


def preview_alerts(news_items: list[NewsItem], impacts: list[Impact], tracked_asset_symbols: list[str], enabled_rules: list[AlertRuleName], min_confidence: str, limit: int, data_source_state: str) -> dict[str, Any]:
    tracked = {symbol.strip().upper() for symbol in tracked_asset_symbols if symbol.strip()}
    enabled = set(enabled_rules)
    news_index = {item.id: item for item in news_items}
    minimum = CONFIDENCE_PRIORITY[min_confidence]
    candidates = []
    seen: set[tuple[str, str]] = set()
    for impact in impacts:
        candidate_key = (impact.news_id, impact.asset_symbol.upper())
        if candidate_key in seen or impact.asset_symbol.upper() not in tracked or CONFIDENCE_PRIORITY[impact.confidence] < minimum:
            continue
        news = news_index.get(impact.news_id)
        if news is None:
            continue
        matched = matching_rules(news, impact, enabled)
        if not matched:
            continue
        seen.add(candidate_key)
        candidates.append({"news_id":news.id,"title":news.title,"source_name":news.source,"published_at":news.published_at,"asset_symbol":impact.asset_symbol,"asset_name":impact.asset_name,"asset_type":impact.asset_type,"relation_type":impact.relation_type,"confidence":impact.confidence,"matched_rules":matched,"reason":reason_for(matched),"provenance_status":news.provenance_status or ("fixture" if data_source_state == "fixture_fallback" else "unknown")})
    candidates.sort(key=lambda item: item["title"])
    candidates.sort(key=lambda item: item["asset_symbol"])
    candidates.sort(key=lambda item: _published_timestamp(item["published_at"]), reverse=True)
    candidates.sort(key=lambda item: CONFIDENCE_PRIORITY[item["confidence"]], reverse=True)
    limited = candidates[:limit]
    return {"generated_at":utc_now(),"data_source_state":data_source_state,"tracked_asset_count":len(tracked),"candidate_count":len(limited),"candidates":limited}
