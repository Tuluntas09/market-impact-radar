import json
import sqlite3
import uuid
from pathlib import Path

from ..compliance import is_compliant
from ..db import connect, initialize_database, utc_now
from ..impact_engine import map_news
from ..models import NewsItem
from .dedup import find_duplicate
from .models import IngestionSummary
from .normalizer import normalize_item
from .providers import NewsProvider

ID_NAMESPACE = uuid.UUID("50ba674a-d60b-49b9-a04b-f8458976aabc")


class IngestionService:
    def __init__(self, database: str | Path | None = None):
        self.database = database
        initialize_database(database)

    def run(self, provider: NewsProvider) -> IngestionSummary:
        started_at = utc_now()
        raw_items = provider.fetch_items()
        inserted = duplicates = errors = 0
        message = "Fixture ingestion completed."
        with connect(self.database) as connection:
            cursor = connection.execute(
                "INSERT INTO ingestion_runs (provider_name, started_at, status, fetched_count) VALUES (?, ?, ?, ?)",
                (provider.provider_name, started_at, "running", len(raw_items)),
            )
            run_id = cursor.lastrowid
            try:
                for raw in raw_items:
                    item = normalize_item(raw, provider)
                    if not is_compliant(f"{item.title} {item.summary}"):
                        errors += 1
                        continue
                    if find_duplicate(connection, item):
                        duplicates += 1
                        continue
                    news_id = str(uuid.uuid5(ID_NAMESPACE, item.content_hash))
                    now = utc_now()
                    connection.execute(
                        """INSERT INTO news_items
                        (id, external_id, source_name, source_type, title, summary, url, language,
                         published_at, fetched_at, normalized_at, content_hash, raw_hash,
                         provenance_status, license_note, category, tags_json, created_at)
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                        (news_id, item.external_id, item.source_name, item.source_type, item.title,
                         item.summary, item.url, item.language, item.published_at, item.fetched_at,
                         now, item.content_hash, item.raw_hash, item.provenance_status,
                         item.license_note, item.category, json.dumps(item.tags), now),
                    )
                    domain_news = NewsItem(id=news_id, source=item.source_name, published_at=item.published_at,
                        title=item.title, summary=item.summary, category=item.category, tags=list(item.tags))
                    for impact in map_news(domain_news):
                        connection.execute(
                            """INSERT INTO news_asset_impacts
                            (news_id, asset_symbol, asset_name, asset_type, relation_type,
                             confidence, explanation, created_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
                            (impact.news_id, impact.asset_symbol, impact.asset_name, impact.asset_type,
                             impact.relation_type, impact.confidence, impact.explanation, now),
                        )
                    inserted += 1
                finished_at = utc_now()
                status = "success" if errors == 0 else "partial"
                connection.execute(
                    """UPDATE ingestion_runs SET finished_at=?, status=?, inserted_count=?,
                    duplicate_count=?, error_count=?, message=? WHERE id=?""",
                    (finished_at, status, inserted, duplicates, errors, message, run_id),
                )
            except (sqlite3.Error, ValueError) as exc:
                finished_at = utc_now()
                status = "failed"
                errors += 1
                message = f"Ingestion failed: {type(exc).__name__}"
                connection.execute(
                    "UPDATE ingestion_runs SET finished_at=?, status=?, error_count=?, message=? WHERE id=?",
                    (finished_at, status, errors, message, run_id),
                )
                raise
        return IngestionSummary(provider_name=provider.provider_name, status=status,
            fetched_count=len(raw_items), inserted_count=inserted, updated_count=0,
            duplicate_count=duplicates, error_count=errors, started_at=started_at,
            finished_at=finished_at, message=message)
