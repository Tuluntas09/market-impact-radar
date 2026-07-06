import hashlib
import json
import re
from datetime import datetime, timezone

from .models import CanonicalNewsItem, RawProviderItem
from .providers import NewsProvider

FIXTURE_FETCHED_AT = "2026-07-05T10:00:00Z"


def _clean(value: str) -> str:
    return re.sub(r"\s+", " ", value).strip()


def _hash(payload: object) -> str:
    encoded = json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def normalize_item(raw: RawProviderItem, provider: NewsProvider, fetched_at: str | None = None) -> CanonicalNewsItem:
    title = _clean(raw.title)
    summary = _clean(raw.summary)
    published_at = raw.published_at.strip()
    fetched = fetched_at or (FIXTURE_FETCHED_AT if provider.provenance_status == "fixture" else datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"))
    raw_payload = {
        "external_id": raw.external_id, "source_name": raw.source_name, "title": raw.title,
        "summary": raw.summary, "published_at": raw.published_at, "category": raw.category,
        "tags": list(raw.tags), "url": raw.url, "language": raw.language, "extra": raw.extra,
    }
    content_payload = {"title": title.casefold(), "summary": summary.casefold(), "published_at": published_at}
    return CanonicalNewsItem(
        external_id=raw.external_id, source_name=_clean(raw.source_name), source_type=provider.source_type,
        title=title, summary=summary, url=raw.url, language=raw.language.lower(), published_at=published_at,
        fetched_at=fetched, raw_hash=_hash(raw_payload), content_hash=_hash(content_payload),
        provenance_status=provider.provenance_status, license_note=provider.license_note,
        category=_clean(raw.category), tags=tuple(raw.tags),
    )
