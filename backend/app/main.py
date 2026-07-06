import json
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from .alerts.models import AlertPreviewRequest
from .alerts.rules import alert_rule_metadata
from .alerts.service import preview_alerts
from .analytics import build_impact_map
from .asset_detail import build_asset_detail
from .db import connect, initialize_database
from .fixtures import ASSETS, NEWS_ITEMS
from .impact_engine import map_all_news
from .ingestion.fixture_provider import FixtureNewsProvider
from .ingestion.provider_readiness import provider_readiness
from .ingestion.provider_registry import create_executable_provider, get_provider_metadata, list_providers
from .ingestion.service import IngestionService
from .models import Asset, Impact, IngestionRun, NewsItem


@asynccontextmanager
async def lifespan(_: FastAPI):
    initialize_database()
    yield


app = FastAPI(title="Market Impact Radar API", version="0.8.0", description="Descriptive news-to-asset relationships. This is not investment advice.", lifespan=lifespan)
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"], allow_methods=["GET", "POST"], allow_headers=["*"])


class IngestionRequest(BaseModel):
    provider: str


def _database_news() -> list[NewsItem]:
    initialize_database()
    with connect() as connection:
        rows = connection.execute("SELECT * FROM news_items ORDER BY published_at DESC").fetchall()
    return [NewsItem(id=row["id"], source=row["source_name"], published_at=row["published_at"],
        title=row["title"], summary=row["summary"], category=row["category"], tags=json.loads(row["tags_json"]),
        source_type=row["source_type"], external_id=row["external_id"], url=row["url"],
        fetched_at=row["fetched_at"], provenance_status=row["provenance_status"],
        license_note=row["license_note"]) for row in rows]


def _database_impacts() -> list[Impact]:
    initialize_database()
    with connect() as connection:
        rows = connection.execute("SELECT * FROM news_asset_impacts ORDER BY id").fetchall()
    keys = ("news_id", "asset_symbol", "asset_name", "asset_type", "relation_type", "confidence", "explanation")
    return [Impact(**{key: row[key] for key in keys}) for row in rows]


def current_news() -> list[NewsItem]:
    stored = _database_news()
    if stored:
        return stored
    return [item.model_copy(update={
        "source_type": "local_fixture",
        "external_id": item.id,
        "url": f"https://fixtures.local/news/{item.id}",
        "fetched_at": "2026-07-05T10:00:00Z",
        "provenance_status": "fixture",
        "license_note": "Local deterministic fixture data for development only.",
    }) for item in NEWS_ITEMS]


def current_impacts() -> list[Impact]:
    stored = _database_impacts()
    return stored if stored else map_all_news(NEWS_ITEMS)


def filtered_impacts(asset_symbol: str | None = None) -> list[Impact]:
    all_impacts = current_impacts()
    if asset_symbol is None:
        return all_impacts
    normalized_symbol = asset_symbol.strip().upper()
    return [impact for impact in all_impacts if impact.asset_symbol.upper() == normalized_symbol]


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/news", response_model=list[NewsItem])
def news(asset_symbol: str | None = Query(default=None)) -> list[NewsItem]:
    items = current_news()
    if asset_symbol is None:
        return items
    matching_ids = {impact.news_id for impact in filtered_impacts(asset_symbol)}
    return [item for item in items if item.id in matching_ids]


@app.get("/assets", response_model=list[Asset])
def assets() -> list[Asset]:
    return ASSETS


@app.get("/assets/{asset_symbol}/detail")
def asset_detail(asset_symbol: str, include_alert_preview: bool = False,
                 min_confidence: str = Query(default="low", pattern="^(low|medium|high)$"),
                 relation_type: str | None = None, limit: int = Query(default=20, ge=1, le=100)):
    normalized = asset_symbol.strip().upper()
    asset = next((item for item in ASSETS if item.symbol.upper() == normalized), None)
    if asset is None:
        raise HTTPException(status_code=404, detail=f"Asset '{normalized}' is not available.")
    stored_news = _database_news()
    if stored_news:
        detail_news, detail_impacts, source_state = stored_news, _database_impacts(), "persisted"
    else:
        detail_news, detail_impacts, source_state = current_news(), map_all_news(NEWS_ITEMS), "fixture_fallback"
    return build_asset_detail(asset, detail_news, detail_impacts, source_state,
                              include_alert_preview=include_alert_preview, min_confidence=min_confidence,
                              relation_type=relation_type, limit=limit)


@app.get("/impacts", response_model=list[Impact])
def impacts(asset_symbol: str | None = Query(default=None)) -> list[Impact]:
    return filtered_impacts(asset_symbol)


@app.get("/analytics/impact-map")
def impact_map(
    asset_type: str | None = None,
    relation_type: str | None = None,
    confidence: str | None = None,
    asset_symbol: str | None = None,
    limit: int = Query(default=10, ge=1, le=100),
):
    stored_news = _database_news()
    if stored_news:
        analytics_news = stored_news
        analytics_impacts = _database_impacts()
        source_state = "persisted"
    else:
        analytics_news = current_news()
        analytics_impacts = map_all_news(NEWS_ITEMS)
        source_state = "fixture_fallback"
    return build_impact_map(
        analytics_news, analytics_impacts, ASSETS, source_state,
        asset_type=asset_type, relation_type=relation_type, confidence=confidence,
        asset_symbol=asset_symbol, limit=limit,
    )


@app.get("/alerts/rules")
def alerts_rules():
    return alert_rule_metadata()

@app.post("/alerts/preview")
def alerts_preview(request: AlertPreviewRequest):
    stored_news = _database_news()
    if stored_news:
        preview_news, preview_impacts, source_state = stored_news, _database_impacts(), "persisted"
    else:
        preview_news, preview_impacts, source_state = current_news(), map_all_news(NEWS_ITEMS), "fixture_fallback"
    return preview_alerts(preview_news, preview_impacts, request.tracked_asset_symbols, request.enabled_rules, request.min_confidence, request.limit, source_state)


@app.get("/providers")
def providers():
    return [provider.to_dict() for provider in list_providers()]


@app.get("/providers/readiness")
def providers_readiness():
    return provider_readiness()


@app.get("/providers/{provider_name}")
def provider_detail(provider_name: str):
    metadata = get_provider_metadata(provider_name)
    if metadata is None:
        raise HTTPException(status_code=404, detail="Provider is not registered.")
    return metadata.to_dict()


@app.post("/ingestion/run", response_model=IngestionRun)
def run_ingestion(request: IngestionRequest) -> IngestionRun:
    metadata = get_provider_metadata(request.provider)
    if metadata is None:
        raise HTTPException(status_code=400, detail="Provider is not registered.")
    if not metadata.execution_allowed:
        raise HTTPException(status_code=403, detail=f"{metadata.display_name} is disabled pending authorization and terms review.")
    provider = create_executable_provider(request.provider)
    if provider is None:
        raise HTTPException(status_code=403, detail="Provider execution is not available.")
    return IngestionRun(**IngestionService().run(provider).__dict__)


def _run_model(row) -> IngestionRun:
    return IngestionRun(**dict(row))


@app.get("/ingestion/runs", response_model=list[IngestionRun])
def ingestion_runs() -> list[IngestionRun]:
    initialize_database()
    with connect() as connection:
        rows = connection.execute("SELECT * FROM ingestion_runs ORDER BY id DESC LIMIT 50").fetchall()
    return [_run_model(row) for row in rows]


@app.get("/ingestion/status", response_model=IngestionRun)
def ingestion_status() -> IngestionRun:
    initialize_database()
    with connect() as connection:
        row = connection.execute("SELECT * FROM ingestion_runs ORDER BY id DESC LIMIT 1").fetchone()
    return _run_model(row) if row else IngestionRun(status="never_run", message="No ingestion run has been recorded.")
