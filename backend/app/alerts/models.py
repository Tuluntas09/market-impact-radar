from typing import Literal
from pydantic import BaseModel, Field
from ..models import Confidence

AlertRuleName = Literal["high_confidence_watchlist_match","medium_confidence_direct_match","macro_currency_watchlist_match","commodity_watchlist_match","crypto_watchlist_match","company_disclosure_watchlist_match"]
DEFAULT_RULES: list[AlertRuleName] = ["high_confidence_watchlist_match","medium_confidence_direct_match","macro_currency_watchlist_match","commodity_watchlist_match","crypto_watchlist_match","company_disclosure_watchlist_match"]


class AlertPreviewRequest(BaseModel):
    tracked_asset_symbols: list[str] = Field(default_factory=list)
    enabled_rules: list[AlertRuleName] = Field(default_factory=lambda: DEFAULT_RULES.copy())
    min_confidence: Confidence = "medium"
    limit: int = Field(default=20, ge=1, le=100)
