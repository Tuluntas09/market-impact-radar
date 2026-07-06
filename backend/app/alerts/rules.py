from collections.abc import Callable
from ..models import Impact, NewsItem
from .models import AlertRuleName, DEFAULT_RULES

CONFIDENCE_PRIORITY = {"low": 1, "medium": 2, "high": 3}
RulePredicate = Callable[[NewsItem, Impact], bool]
RULES: dict[AlertRuleName, RulePredicate] = {
    "high_confidence_watchlist_match": lambda news, impact: impact.confidence == "high",
    "medium_confidence_direct_match": lambda news, impact: impact.relation_type == "direct" and CONFIDENCE_PRIORITY[impact.confidence] >= 2,
    "macro_currency_watchlist_match": lambda news, impact: impact.asset_type == "currency" and impact.relation_type == "macro",
    "commodity_watchlist_match": lambda news, impact: impact.asset_type == "commodity",
    "crypto_watchlist_match": lambda news, impact: impact.asset_type == "crypto",
    "company_disclosure_watchlist_match": lambda news, impact: news.category.casefold() == "company" and impact.relation_type == "direct",
}
RULE_METADATA: dict[AlertRuleName, dict[str, object]] = {
    "high_confidence_watchlist_match": {"label":"High-confidence tracked match","description":"Matches tracked assets with high-confidence mappings. Preview only; no notification is sent.","default_enabled":True,"applies_to_relation_types":[],"applies_to_asset_types":[],"min_confidence_supported":"high","preview_only":True},
    "medium_confidence_direct_match": {"label":"Direct tracked match","description":"Matches direct relations to tracked assets at medium-or-higher confidence. Preview only; no notification is sent.","default_enabled":True,"applies_to_relation_types":["direct"],"applies_to_asset_types":[],"min_confidence_supported":"medium","preview_only":True},
    "macro_currency_watchlist_match": {"label":"Macro currency match","description":"Matches tracked currency assets linked through macro relations. Preview only; no notification is sent.","default_enabled":True,"applies_to_relation_types":["macro"],"applies_to_asset_types":["currency"],"min_confidence_supported":"low","preview_only":True},
    "commodity_watchlist_match": {"label":"Commodity match","description":"Matches mappings to tracked commodity assets. Preview only; no notification is sent.","default_enabled":True,"applies_to_relation_types":[],"applies_to_asset_types":["commodity"],"min_confidence_supported":"low","preview_only":True},
    "crypto_watchlist_match": {"label":"Crypto asset match","description":"Matches mappings to tracked crypto assets. Preview only; no notification is sent.","default_enabled":True,"applies_to_relation_types":["crypto"],"applies_to_asset_types":["crypto"],"min_confidence_supported":"low","preview_only":True},
    "company_disclosure_watchlist_match": {"label":"Company disclosure match","description":"Matches company disclosures with direct relations to tracked assets. Preview only; no notification is sent.","default_enabled":True,"applies_to_relation_types":["direct"],"applies_to_asset_types":["equity"],"min_confidence_supported":"low","preview_only":True},
}
REASONS: dict[AlertRuleName, str] = {
    "high_confidence_watchlist_match": "This item is an alert candidate because it maps to a tracked asset with high confidence.",
    "medium_confidence_direct_match": "This item is an alert candidate because it has a direct relation to a tracked asset at or above medium confidence.",
    "macro_currency_watchlist_match": "This item is an alert candidate because a macro relation maps to a tracked currency.",
    "commodity_watchlist_match": "This item is an alert candidate because it maps to a tracked commodity under the selected local rules.",
    "crypto_watchlist_match": "This item is an alert candidate because it maps to a tracked crypto asset with high or medium confidence.",
    "company_disclosure_watchlist_match": "This item is an alert candidate because a company disclosure maps directly to a tracked asset.",
}
REASON_PRIORITY: list[AlertRuleName] = ["company_disclosure_watchlist_match","crypto_watchlist_match","commodity_watchlist_match","macro_currency_watchlist_match","medium_confidence_direct_match","high_confidence_watchlist_match"]


def alert_rule_metadata() -> list[dict[str, object]]:
    return [{"id": rule_id, **RULE_METADATA[rule_id]} for rule_id in DEFAULT_RULES]


def matching_rules(news: NewsItem, impact: Impact, enabled_rules: set[AlertRuleName]) -> list[AlertRuleName]:
    return [name for name in DEFAULT_RULES if name in enabled_rules and RULES[name](news, impact)]


def reason_for(matched_rules: list[AlertRuleName]) -> str:
    for name in REASON_PRIORITY:
        if name in matched_rules:
            return REASONS[name]
    return "This item is an alert candidate because it matches the selected local rules."
