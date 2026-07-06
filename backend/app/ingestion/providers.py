from typing import Protocol

from .models import RawProviderItem


class NewsProvider(Protocol):
    provider_name: str
    source_type: str
    provenance_status: str
    license_note: str

    def fetch_items(self) -> list[RawProviderItem]: ...
