from dataclasses import asdict, dataclass
from typing import Literal

from .fixture_provider import FixtureNewsProvider

ProviderStatus = Literal["enabled", "disabled", "requires_terms_review", "requires_credentials", "not_implemented"]


@dataclass(frozen=True)
class ProviderMetadata:
    provider_name: str
    display_name: str
    source_type: str
    status: ProviderStatus
    execution_allowed: bool
    supports_news: bool
    supports_company_disclosures: bool
    supports_symbols: bool
    supports_topics: bool
    requires_api_key: bool
    requires_license_review: bool
    attribution_required: bool
    redistribution_restricted: bool | None
    notes: str

    def to_dict(self) -> dict[str, object]:
        return asdict(self)


PROVIDERS = (
    ProviderMetadata("fixture", "Fixture provider", "local_fixture", "enabled", True, True, True, True, True, False, False, False, False, "Local deterministic development data. The only executable provider."),
    ProviderMetadata("kap_stub", "KAP adapter stub", "official_source_stub", "requires_terms_review", False, False, True, True, False, False, True, True, None, "Authorized integration, attribution, retention, and redistribution review pending."),
    ProviderMetadata("alpha_vantage_stub", "Alpha Vantage adapter stub", "licensed_provider_stub", "requires_terms_review", False, True, False, True, True, True, True, True, None, "Terms, credentials, attribution, caching, and redistribution review pending."),
    ProviderMetadata("finnhub_stub", "Finnhub adapter stub", "licensed_provider_stub", "requires_terms_review", False, True, False, True, True, True, True, True, None, "Terms, credentials, attribution, caching, and redistribution review pending."),
)
PROVIDER_INDEX = {provider.provider_name: provider for provider in PROVIDERS}


def list_providers() -> list[ProviderMetadata]:
    return list(PROVIDERS)


def get_provider_metadata(provider_name: str) -> ProviderMetadata | None:
    return PROVIDER_INDEX.get(provider_name)


def create_executable_provider(provider_name: str):
    metadata = get_provider_metadata(provider_name)
    if metadata is None or not metadata.execution_allowed:
        return None
    if provider_name == "fixture":
        return FixtureNewsProvider()
    return None
