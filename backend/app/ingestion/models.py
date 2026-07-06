from dataclasses import dataclass, field


@dataclass(frozen=True)
class RawProviderItem:
    external_id: str | None
    source_name: str
    title: str
    summary: str
    published_at: str
    category: str
    tags: tuple[str, ...]
    url: str | None = None
    language: str = "en"
    extra: dict[str, object] = field(default_factory=dict)


@dataclass(frozen=True)
class CanonicalNewsItem:
    external_id: str | None
    source_name: str
    source_type: str
    title: str
    summary: str
    url: str | None
    language: str
    published_at: str
    fetched_at: str
    raw_hash: str
    content_hash: str
    provenance_status: str
    license_note: str
    category: str
    tags: tuple[str, ...]


@dataclass(frozen=True)
class IngestionSummary:
    provider_name: str
    status: str
    fetched_count: int
    inserted_count: int
    updated_count: int
    duplicate_count: int
    error_count: int
    started_at: str
    finished_at: str
    message: str
