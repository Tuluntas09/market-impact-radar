from typing import Literal

from pydantic import BaseModel

AssetType = Literal["index", "sector_index", "currency", "commodity", "crypto", "equity"]
RelationType = Literal["direct", "indirect", "sector", "macro", "currency", "commodity", "crypto"]
Confidence = Literal["high", "medium", "low"]


class Asset(BaseModel):
    symbol: str
    name: str
    asset_type: AssetType


class NewsItem(BaseModel):
    id: str
    source: str
    published_at: str
    title: str
    summary: str
    category: str
    tags: list[str]
    source_type: str | None = None
    external_id: str | None = None
    url: str | None = None
    fetched_at: str | None = None
    provenance_status: str | None = None
    license_note: str | None = None


class Impact(BaseModel):
    news_id: str
    asset_symbol: str
    asset_name: str
    asset_type: AssetType
    relation_type: RelationType
    confidence: Confidence
    explanation: str


class IngestionRun(BaseModel):
    id: int | None = None
    provider_name: str | None = None
    started_at: str | None = None
    finished_at: str | None = None
    status: str
    fetched_count: int = 0
    inserted_count: int = 0
    updated_count: int = 0
    duplicate_count: int = 0
    error_count: int = 0
    message: str | None = None
