from ..fixtures import NEWS_ITEMS
from .models import RawProviderItem


class FixtureNewsProvider:
    provider_name = "fixture"
    source_type = "local_fixture"
    provenance_status = "fixture"
    license_note = "Local deterministic fixture data for development only."

    def fetch_items(self) -> list[RawProviderItem]:
        return [
            RawProviderItem(
                external_id=item.id,
                source_name=item.source,
                title=item.title,
                summary=item.summary,
                published_at=item.published_at,
                category=item.category,
                tags=tuple(item.tags),
                url=f"https://fixtures.local/news/{item.id}",
                language="en",
            )
            for item in NEWS_ITEMS
        ]
